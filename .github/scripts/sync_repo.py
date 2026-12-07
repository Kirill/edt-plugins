import json
import os
import re
import sys
import time
import urllib.request
from urllib.parse import urlparse
import xml.etree.ElementTree as ET
from pathlib import Path

PLUGINS_FILE = Path("plugins.json")
README_FILE = Path("README.md")
XML_FILES = [
    Path("repository/compositeContent.xml"),
    Path("repository/compositeArtifacts.xml"),
]


def build_repo_url(p: dict) -> str:
    if p.get("repo"):
        return p["repo"]
    host = p.get("repo_host", "github.com")
    label = p.get("repo_label", "")
    if host == "edt.1c.ru":
        return f"https://{host}{p.get('location_path', '')}"
    return f"https://{host}/{label}"


def build_location_url(p: dict) -> str:
    if p.get("location"):
        return p["location"]
    host = p.get("location_host", "").strip()
    path = p.get("location_path", "").strip()
    if not host:
        return ""
    if not host.startswith("http"):
        host = f"https://{host}"
    return f"{host.rstrip('/')}/{path.lstrip('/')}"


def get_latest_zip_url(repo_label: str, token: str) -> str | None:
    api_url = "https://api.github.com/repos/" + f"{repo_label}/releases/latest"
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(api_url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            for asset in data.get("assets", []):
                if asset.get("name", "").endswith(".zip"):
                    return f"jar:{asset['browser_download_url']}!/"
    except Exception as e:
        print(f"Warning: failed to fetch release for {repo_label}: {e}")
    return None


def update_composite_xmls(plugins: list) -> bool:
    locations = [loc for p in plugins if (loc := build_location_url(p))]
    ts = str(int(time.time() * 1000))
    changed = False

    for xml_path in XML_FILES:
        if not xml_path.exists():
            continue
        raw_before = xml_path.read_text(encoding="utf-8")
        tree = ET.parse(xml_path)
        root = tree.getroot()

        for prop in root.findall("./properties/property"):
            if prop.get("name") == "p2.timestamp":
                prop.set("value", ts)

        children_el = root.find("children")
        if children_el is None:
            children_el = ET.SubElement(root, "children")
        else:
            children_el.clear()

        children_el.set("size", str(len(locations)))
        for loc in locations:
            ET.SubElement(children_el, "child", {"location": loc})

        ET.indent(tree, space="  ")
        headers = [l for l in raw_before.splitlines() if l.strip().startswith("<?")]
        raw_after = "\n".join(headers) + "\n" + ET.tostring(root, encoding="unicode") + "\n"

        if re.findall(r"location=['\"]([^'\"]+)['\"]", raw_before) != locations:
            xml_path.write_text(raw_after, encoding="utf-8")
            changed = True

    return changed


def render_readme(plugins: list) -> None:
    categories = [
        "🛠️ Разработка и 1С-инструменты",
        "🔀 Git и контроль версий",
        "🧪 Тестирование",
        "🤖 ИИ-ассистенты",
        "🎨 Редактор и интерфейс",
    ]
    blocks = []
    for cat in categories:
        items = [p for p in plugins if p["category"] == cat]
        if not items:
            continue
        lines = [
            f"### {cat}\n",
            "| Плагин | Исходный репозиторий | Лицензия | Описание |",
            "|:--- |:--- |:--- |:--- |",
        ]
        for p in items:
            repo_url = build_repo_url(p)
            lic = p.get("license") or "—"
            lines.append(
                f"| **{p['name']}** | [{p['repo_label']}]({repo_url}) | {lic} | {p['description']} |"
            )
        blocks.append("\n".join(lines))

    readme = README_FILE.read_text(encoding="utf-8")
    readme = re.sub(r"(Plugins-)\d+(%20active)", rf"\g<1>{len(plugins)}\g<2>", readme)
    tables_md = "\n\n".join(blocks)
    readme = re.sub(
        r"(<!-- PLUGINS_START -->).*?(<!-- PLUGINS_END -->)",
        rf"\1\n\n{tables_md}\n\n\2",
        readme,
        flags=re.DOTALL,
    )
    README_FILE.write_text(readme, encoding="utf-8")


def parse_issue(body: str) -> dict:
    sections = re.split(r"^###\s+", body, flags=re.MULTILINE)
    data = {}
    for sec in sections[1:]:
        lines = sec.strip().splitlines()
        if lines:
            val = "\n".join(lines[1:]).strip()
            data[lines[0].strip()] = "" if val == "_No response_" else val
    return data


def cmd_add_from_issue():
    parsed = parse_issue(os.environ.get("ISSUE_BODY", ""))
    token = os.environ.get("GH_TOKEN", "")
    plugins = json.loads(PLUGINS_FILE.read_text(encoding="utf-8"))

    repo_url = parsed.get("Ссылка на исходный репозиторий", "").rstrip("/")
    parsed_repo = urlparse(repo_url)
    repo_host = parsed_repo.netloc.removeprefix("www.") or "github.com"
    repo_label = parsed_repo.path.strip("/")

    is_release = "GitHub Releases" in parsed.get("Тип источника обновлений", "")
    raw_site = parsed.get("Ссылка на Update Site (или прямой URL на .zip релиза)", "").strip()

    if is_release:
        location = get_latest_zip_url(repo_label, token) or (
            f"jar:{raw_site}!/" if raw_site.endswith(".zip") else raw_site
        )
        source_type = "github_release"
        loc_host, loc_path = "", ""
    else:
        parsed_site = urlparse(raw_site if raw_site.endswith("/") else f"{raw_site}/")
        location = ""
        source_type = "update_site"
        loc_host = parsed_site.netloc
        loc_path = parsed_site.path

    new_plugin = {
        "name": parsed.get("Название плагина", ""),
        "repo_label": repo_label,
        "repo_host": repo_host,
        "source_type": source_type,
        "location": location,
        "location_host": loc_host,
        "location_path": loc_path,
        "license": parsed.get("Лицензия") or "—",
        "category": parsed.get("Категория", "🛠️ Разработка и 1С-инструменты"),
        "description": parsed.get("Краткое описание плагина", "").replace("\n", " "),
    }

    if not any(p.get("repo_label") == repo_label for p in plugins):
        plugins.append(new_plugin)
        PLUGINS_FILE.write_text(
            json.dumps(plugins, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

    render_readme(plugins)
    update_composite_xmls(plugins)


def cmd_update_releases():
    token = os.environ.get("GH_TOKEN", "")
    plugins = json.loads(PLUGINS_FILE.read_text(encoding="utf-8"))
    any_updated = False

    for p in plugins:
        if p.get("source_type") == "github_release":
            latest = get_latest_zip_url(p["repo_label"], token)
            if latest and latest != build_location_url(p):
                p["location"] = latest
                any_updated = True

    if any_updated:
        PLUGINS_FILE.write_text(
            json.dumps(plugins, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        update_composite_xmls(plugins)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "add-from-issue":
        cmd_add_from_issue()
    elif mode == "update-releases":
        cmd_update_releases()
    elif mode == "render-readme":
        render_readme(json.loads(PLUGINS_FILE.read_text(encoding="utf-8")))
