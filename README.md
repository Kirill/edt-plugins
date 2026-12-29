<div align="center">

# 🧩 Репозиторий плагинов для 1C:EDT

**Единый агрегатор актуальных и проверенных плагинов для 1C:Enterprise Development Tools**

[![1C:EDT](https://img.shields.io/badge/1C%3AEDT-2026.1%20%7C%202026.2-blue?style=flat-square)](https://edt.1c.ru/)
[![Plugins](https://img.shields.io/badge/Plugins-16%20active-success?style=flat-square)](#-состав-репозитория)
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

<!-- PLUGINS_START -->

### 🛠️ Разработка и 1С-инструменты

| Плагин | Исходный репозиторий | Лицензия | Описание |
|:--- |:--- |:--- |:--- |
| **EDT Comfort (Комфорт)** | [tormozit/EDT.Comfort](https://github.com/tormozit/EDT.Comfort) | MIT | Навигация, наборы объектов, направляющие отступов, улучшения редактора BSL, отладка, сравнение и интеграция с ИР. |
| **EDT Extension Tweaks** | [Xelgo/edt-extension-tweaks](https://github.com/Xelgo/edt-extension-tweaks) | EPL-2.0 | Плагин упрощает работу с расширениями, внешними обработками и отчетами, конструктором запросов, контекстной подсказкой результатов запросов и параметров методов, отбором измененных Git-объектов в Навигаторе, обновлением ИБ из EDT и методами &ИзменениеИКонтроль. |
| **Disable Editing Plugin** | [marmyshev/edt-editing](https://gitlab.com/marmyshev/edt-editing) | EPL-2.0 | Блокировка редактирования объектов на поддержке по правилам и цветовая индикация режима «только для чтения». |
| **Configuration Repository (PluginEDT)** | [ZigRinat85/PluginEDT](https://github.com/ZigRinat85/PluginEDT) | EPL-2.0 | Подключение и работа со стандартным хранилищем конфигурации 1С напрямую из среды EDT. |
| **EDT Favorites** | [pavel-aparin/edt-favorites](https://github.com/pavel-aparin/edt-favorites) | — | Фильтрация дерева объектов в Навигаторе (только измененные и избранные объекты), быстрый переход по списку, а также открытие Проводника, Git-shell и VSCode из контекстного меню. |
| **Консоль администрирования кластеров 1С** | [pavel-aparin/edt-admin-console](https://github.com/pavel-aparin/edt-admin-console) | MIT | Переключение между кластерами разных версий платформы без перерегистрации утилит, просмотр серверов и баз, управление блокировками и отключение сеансов. |

### 🔀 Git и контроль версий

| Плагин | Исходный репозиторий | Лицензия | Описание |
|:--- |:--- |:--- |:--- |
| **Git Flow** | [Oxotka/git-flow-edt](https://github.com/Oxotka/git-flow-edt) | MIT | Удобная Git-панель: подготовка файлов, коммиты, синхронизация, управление ветками, граф истории и создание PR/MR. |
| **EDT Fast Button** | [Jimmo910/edt-fast-button](https://github.com/Jimmo910/edt-fast-button) | EPL-2.0 | Быстрые кнопки безопасных Git-операций на панели инструментов EDT. |

### 🧪 Тестирование

| Плагин | Исходный репозиторий | Лицензия | Описание |
|:--- |:--- |:--- |:--- |
| **YAXUnit Runner** | [bia-technologies/edt-test-runner](https://github.com/bia-technologies/edt-test-runner) | Apache-2.0 | Запуск и отладка модульных тестов YAXUnit прямо из 1C:EDT (требует расширения YAXUnit .cfe в ИБ). |

### 🤖 ИИ-ассистенты

| Плагин | Исходный репозиторий | Лицензия | Описание |
|:--- |:--- |:--- |:--- |
| **EDT MCP Server** | [ditrixnew/EDT-MCP](https://github.com/ditrixnew/EDT-MCP) | AGPL-3.0 | Сервер Model Context Protocol для подключения ИИ-ассистентов к среде разработки EDT. |
| **AI-EDT** | [Desko77/ai-edt](https://github.com/Desko77/ai-edt) | AGPL-3.0 | MCP-сервер в виде плагина внутри запущенного экземпляра 1C:EDT: даёт AI-ассистентам (Claude, Cursor, GitHub Copilot) семантический доступ к метаданным и BSL, управлению отладчиком, проверке проекта и работе с подключённой информационной базой. |

### 🎨 Редактор и интерфейс

| Плагин | Исходный репозиторий | Лицензия | Описание |
|:--- |:--- |:--- |:--- |
| **AnyEdit Tools** | [iloveeclipse/anyedittools](https://github.com/iloveeclipse/anyedittools) | EPL-2.0 | Конвертация регистров и кодировок, сравнение с буфером обмена, автоформатирование и очистка пробелов при сохранении. |
| **Language Tool** | [1C:EDT Official](https://edt.1c.ru) | Proprietary | Официальный плагин проверки орфографии и грамматики в коде и комментариях от фирмы «1С». |
| **LiClipseText** | [fabioz/liclipsetext](https://github.com/fabioz/liclipsetext) | EPL-1.0 | Подсветка синтаксиса для дополнительных форматов файлов (JSON, YAML, Markdown, XML и др.). |
| **Темы для 1С:EDT** | [litonchik/ones_edt_themes](https://github.com/litonchik/ones_edt_themes) | MIT | Цветовые темы интерфейса и редакторов для 1С:EDT 2026. 11 палитр, настройка цветов и шрифта, подсветка BSL и языка запросов. |
| **EDT Console Tab** | [pavel-aparin/edt-console-tab](https://github.com/pavel-aparin/edt-console-tab) | — | Встроенный терминал (git-bash) на базе Eclipse TM Terminal с автоматическим открытием в корневой директории проекта. |

<!-- PLUGINS_END -->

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

---

## ➕ Добавление нового плагина

Если вы разработали плагин для 1C:EDT или знаете полезный инструмент, которого еще нет в списке, вы можете предложить его для включения в агрегатор:

1. Перейдите во вкладку **[Issues](../../issues/new/choose)** этого репозитория.
2. Выберите шаблон **«Предложить новый плагин»** (*New Plugin Request*).
3. Заполните форму: укажите ссылку на репозиторий, адрес p2 update-site (или архива с релизом) и краткое описание.

После проверки совместимости и корректности метаданных плагин будет добавлен в общий репозиторий.