<div align="center">

# 🧩 Репозиторий плагинов для 1C:EDT

**Единый агрегатор актуальных и проверенных плагинов для 1C:Enterprise Development Tools**

[![1C:EDT](https://img.shields.io/badge/1C%3AEDT-2026.1%20%7C%202026.2-blue?style=flat-square)](https://edt.1c.ru/)
[![Plugins](https://img.shields.io/badge/Plugins-11%20active-success?style=flat-square)](#-состав-репозитория)
[![Auto Update](https://img.shields.io/github/actions/workflow/status/kirill/edt-plugins/update-plugins.yml?label=Auto--Update&style=flat-square)](../../actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)

</div>

---

## 🔗 Быстрое подключение

Скопируйте адрес сайта обновлений:

```text
https://kirill.github.io/edt-plugins/repository/
```

---

## 📦 Состав репозитория

Все плагины подключаются напрямую из официальных репозиториев и релизов авторов.

### 🛠️ Разработка и 1С-инструменты

| Плагин | Исходный репозиторий | Лицензия | Описание |
| :--- | :--- | :--- | :--- |
| **EDT Comfort (Комфорт)** | [tormozit/EDT.Comfort](https://github.com/tormozit/EDT.Comfort) | MIT | Навигация, наборы объектов, направляющие отступов, улучшения редактора BSL, отладка, сравнение и интеграция с ИР. |
| **EDT Extension Tweaks** | [Xelgo/edt-extension-tweaks](https://github.com/Xelgo/edt-extension-tweaks) | EPL-2.0 | Плагин упрощает работу с расширениями, внешними обработками и отчетами, конструктором запросов, контекстной подсказкой результатов запросов и параметров методов, отбором измененных Git-объектов в Навигаторе, обновлением ИБ из EDT и методами &ИзменениеИКонтроль.|
| **Disable Editing Plugin** | [marmyshev/edt-editing](https://gitlab.com/marmyshev/edt-editing) | EPL-2.0 | Блокировка редактирования объектов на поддержке по правилам и цветовая индикация режима «только для чтения». |
| **Configuration Repository (PluginEDT)** | [ZigRinat85/PluginEDT](https://github.com/ZigRinat85/PluginEDT) | EPL-2.0 | Подключение и работа со стандартным хранилищем конфигурации 1С напрямую из среды EDT. |

### 🔀 Git и контроль версий

| Плагин | Исходный репозиторий | Лицензия | Описание |
| :--- | :--- | :--- | :--- |
| **Git Flow** | [Oxotka/git-flow-edt](https://github.com/Oxotka/git-flow-edt) | MIT | Удобная Git-панель: подготовка файлов, коммиты, синхронизация, управление ветками, граф истории и создание PR/MR. |
| **EDT Fast Button** | [Jimmo910/edt-fast-button](https://github.com/Jimmo910/edt-fast-button) | EPL-2.0 | Быстрые кнопки безопасных Git-операций на панели инструментов EDT. |

### 🧪 Тестирование

| Плагин | Исходный репозиторий | Лицензия | Описание |
| :--- | :--- | :--- | :--- |
| **YAXUnit Runner** | [bia-technologies/edt-test-runner](https://github.com/bia-technologies/edt-test-runner) | Apache-2.0 | Запуск и отладка модульных тестов YAXUnit прямо из 1C:EDT *(требует расширения YAXUnit `.cfe` в ИБ)*. |

### 🤖 ИИ-ассистенты

| Плагин | Исходный репозиторий | Лицензия | Описание |
| :--- | :--- | :--- | :--- |
| **EDT MCP Server** | [ditrixnew/EDT-MCP](https://github.com/ditrixnew/EDT-MCP) | AGPL-3.0 | Сервер Model Context Protocol для подключения ИИ-ассистентов к среде разработки EDT. |

### 🎨 Редактор и интерфейс

| Плагин | Исходный репозиторий | Лицензия | Описание |
| :--- | :--- | :--- | :--- |
| **AnyEdit Tools** | [iloveeclipse/anyedittools](https://github.com/iloveeclipse/anyedittools) | EPL-2.0 | Конвертация регистров и кодировок, сравнение с буфером обмена, автоформатирование и очистка пробелов при сохранении. |
| **Language Tool** | [1C:EDT Official](https://edt.1c.ru/downloads/releases/plugins/language-tool/) | Proprietary | Официальный плагин проверки орфографии и грамматики в коде и комментариях от фирмы «1С». |
| **LiClipseText** | [fabioz/liclipsetext](https://github.com/fabioz/liclipsetext) | EPL-1.0 | Подсветка синтаксиса для дополнительных форматов файлов (JSON, YAML, Markdown, XML и др.). |

---

## 🚀 Инструкция по установке в 1C:EDT

1. В 1C:EDT откройте главное меню: **Справка → Установить новое ПО…** (**Help → Install New Software…**).
2. Нажмите **Добавить…** (**Add…**), задайте имя (например, `Kirill EDT Plugins`), вставьте ссылку `https://kirill.github.io/edt-plugins/repository/` и нажмите **Добавить**.
3. Дождитесь загрузки списка доступных плагинов.
4. Отметьте нужные плагины галочками, нажмите **Далее >**, примите лицензионные соглашения и нажмите **Готово**.
5. При появлении предупреждения о неподписанном содержимом нажмите **Install anyway (Всё равно установить)**.
6. После завершения установки согласитесь на **перезапуск 1C:EDT**.

> **💡 Совет:** Рекомендуется устанавливать плагины **по одному**, чтобы при несовместимости с конкретной сборкой EDT сразу выявить проблемный модуль.

---

## 🔄 Обновление плагинов

* Чтобы обновить установленные плагины, выберите **Справка → Проверить наличие обновлений** (**Help → Check for Updates**).
* Если 1C:EDT не видит новую версию, откройте **Справка → Установить новое ПО… → Управление…** (**Manage…**), выберите этот репозиторий и нажмите **Обновить** (**Reload**).
