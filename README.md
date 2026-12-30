# Kotelkin Planfix MCP

[Русский](README.md) | [English](README_EN.md)

MCP-сервер для работы с Planfix REST API.

Проект подключает Planfix к MCP-клиентам через STDIO transport. После настройки токена MCP-клиент может создавать и читать задачи, обновлять сроки и статусы, работать с комментариями, чеклистами, проектами, справочниками, процессами, объектами, кастомными полями и DataTags.

Эта версия документации описывает пакет `v0.1.4`, основанный на опубликованном baseline [`v0.1.3`](https://github.com/AndreiSVetvit/kotelkin-planfix-mcp/releases/tag/v0.1.3); [страница Releases](https://github.com/AndreiSVetvit/kotelkin-planfix-mcp/releases) показывает актуальный опубликованный tag. Это локальный MCP-сервер по STDIO, не hosted-сервис.

## Что Это Даёт

- Один MCP-сервер для Planfix.
- 58 инструментов MCP поверх Planfix REST API.
- Запуск через STDIO, без отдельного web-сервера.
- Авторизация через Planfix bearer token.
- Локальные проверки без вызова Planfix.
- Live QA через настоящий MCP STDIO-сервер на тестовом Planfix-аккаунте.

## Кому Это Полезно

- Пользователям Planfix, которые хотят подключить свой аккаунт к MCP-клиенту.
- Разработчикам, которым нужен практичный и понятный MCP-сервер для Planfix.
- Тем, кто хочет автоматизировать задачи, комментарии, чеклисты, проекты и справочники Planfix через AI-инструменты.

## Требования

- Python 3.12+
- Аккаунт Planfix с доступом к REST API
- `PLANFIX_BASE_URL`: домен вашего аккаунта и `/rest`. Если ПланФикс открывается на planfix.ru, это `https://your-company.planfix.ru/rest`, если на planfix.com, `https://your-company.planfix.com/rest`
- `PLANFIX_TOKEN`

Официальные источники Planfix REST API:

- https://planfix.ru/help/REST_API (для planfix.ru)
- https://planfix.com/ru/help/REST_API (для planfix.com)
- https://help.planfix.com/restapidocs/
- https://help.planfix.com/restapidocs/swagger.json

## Установка

```bash
git clone https://github.com/AndreiSVetvit/kotelkin-planfix-mcp.git
cd kotelkin-planfix-mcp
python -m venv .venv
```

Установите пакет и выполните локальный smoke:

```powershell
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\planfix-mcp-smoke.exe
```

В macOS/Linux используйте `.venv/bin/python -m pip install -e .` и `.venv/bin/planfix-mcp-smoke`. Активация окружения не требуется.

Smoke проверяет регистрацию 58 инструментов локально и не вызывает Planfix.

Для разработки и тестов:

```bash
python -m pip install -e ".[dev]"
```

В PowerShell без активации: ` .\.venv\Scripts\python.exe -m pip install -e ".[dev]" `.

## Настройка

Минимальные переменные окружения:

```bash
# Аккаунт на planfix.ru: https://your-company.planfix.ru/rest
PLANFIX_BASE_URL=https://your-company.planfix.com/rest
PLANFIX_TOKEN=your_token_here
```

Дополнительные настройки:

```bash
PLANFIX_TIMEOUT_SEC=20
PLANFIX_RETRY_MAX=2
PLANFIX_MIN_REQUEST_INTERVAL_SEC=1.0
PLANFIX_STATUS_CHANGE_DELAY_SEC=1.0
PLANFIX_SILENT_DEFAULT=false
LOG_LEVEL=INFO
```

Токен нельзя коммитить в репозиторий. Для локального использования можно сохранить токен в OS keyring:

```bash
planfix-mcp-secrets-init
```

PowerShell без активации: ` .\.venv\Scripts\planfix-mcp-secrets-init.exe `; macOS/Linux: `.venv/bin/planfix-mcp-secrets-init`.

## Запуск

```bash
planfix-mcp-server
```

Или:

```bash
python -m planfix_mcp.server
```

## Конфигурация MCP-Клиента

Для Codex CLI укажите абсолютный путь к команде в `.venv`, чтобы сервер запускался и вне активированного окружения:

```bash
# PowerShell
codex mcp add kotelkin-planfix-mcp -- (Resolve-Path .venv\Scripts\planfix-mcp-server.exe).Path
# macOS/Linux
codex mcp add kotelkin-planfix-mcp -- "$(pwd)/.venv/bin/planfix-mcp-server"
codex mcp list
```

В Codex проверьте подключение через `/mcp`. Для безопасной первой пробы попросите вызвать `planfix_task_get` с `task_id` уже известной задачи и `fields="id,name,status,endDateTime"`. В ответе нужно сообщить только эти четыре поля; не создавать и не менять записи.

Пример формы конфигурации:

```json
{
  "mcpServers": {
    "kotelkin-planfix-mcp": {
      "command": "planfix-mcp-server",
      "env": {
        "PLANFIX_BASE_URL": "https://your-company.planfix.com/rest",
        "PLANFIX_TOKEN": "your_token_here"
      }
    }
  }
}
```

## Как проверить настройки до подключения

После настройки запустите `planfix-mcp-preflight --offline`. Команда проверит локальные параметры и наличие токена без запросов к ПланФикс. Сам токен на экран не выводится. Если проверка укажет на `PLANFIX_BASE_URL`, убедитесь, что адрес начинается с `https://` и заканчивается на `/rest`. Для проверки прав доступа запустите обычный preflight.

[Как проверить поручение в ПланФикс на примере одной задачи — разбор на 1planfix.ru](https://1planfix.ru/mcp/kotelkin-planfix-mcp.html).

## Быстрая Проверка

Проверка регистрации инструментов без вызова Planfix:

```bash
planfix-mcp-smoke
```

PowerShell без активации: `.\.venv\Scripts\planfix-mcp-smoke.exe`; macOS/Linux: `.venv/bin/planfix-mcp-smoke`.

Проверка соответствия официальному Swagger Planfix:

```bash
planfix-mcp-swagger-check
```

Проверка реальных credentials:

```bash
planfix-mcp-secrets-init
planfix-mcp-preflight
```

PowerShell без активации: ` .\.venv\Scripts\planfix-mcp-secrets-init.exe ` и ` .\.venv\Scripts\planfix-mcp-preflight.exe `. macOS/Linux: `.venv/bin/planfix-mcp-secrets-init` и `.venv/bin/planfix-mcp-preflight`.

`planfix-mcp-secrets-init` сохраняет введённые credentials в OS keyring; preflight выполняет только `GET /ping` и `GET /workspace/list`. Проверка списка задач выключена по умолчанию.

Базовая live-проверка через MCP STDIO:

```bash
planfix-mcp-live-qa-basic
```

Расширенная live-проверка на тестовом аккаунте:

```bash
PLANFIX_LIVE_QA_COMMENT_TASK_ID=12345 \
PLANFIX_LIVE_QA_DATATAG_ID=10 \
PLANFIX_LIVE_QA_ASSIGNEE_ID=1 \
PLANFIX_LIVE_QA_DIRECTORY_ID=10 \
planfix-mcp-live-qa-extended
```

Постоянные изменения конфигурации Planfix, например создание custom fields, включаются только отдельным флагом:

```bash
PLANFIX_LIVE_QA_CONFIG_WRITES=1 planfix-mcp-live-qa-extended
```

## Что Умеет MCP

- Задачи: создать, получить, обновить, найти списком.
- Сроки, статусы, исполнители и кастомные поля задач.
- Комментарии: список, добавление, обновление, получение, удаление.
- Чеклисты: создание, список, получение пункта, обновление.
- DataTags: добавление в задачу и к существующему комментарию.
- Проекты: создание, список, группы, шаблоны, получение, обновление, файлы.
- Справочники: группы, список, получение, записи, фильтры.
- Процессы и объекты: списки и статусы.
- Кастомные поля задач и проектов.

Полный список инструментов и примеры входных данных: [MANUAL_QA_EXTENDED_TOOLS.md](MANUAL_QA_EXTENDED_TOOLS.md).

## Пример: прочитать фактические значения задачи

Поручите MCP-клиенту: «Создай задачу `Подготовить предложение клиенту` с описанием `Подготовить черновик и отправить на согласование`, исполнителем по заранее заданному Planfix ID из шаблона и сроком завтра в 17:00 по часовому поясу аккаунта. Добавь чек-лист из пунктов `Подготовить черновик`, `Проверить цену и срок`, `Отправить на согласование`, а также комментарий `Черновик готовится к проверке`. Затем прочитай сохранённые значения задачи через `planfix_task_get`, пункты — через `planfix_task_checklist_get`, комментарий — через `planfix_task_comments_list`; сравни с поручением и не называй запись подтверждённой, если readback недоступен». Для чтения выбранных полей существующая команда `planfix_task_get` принимает:

```json
{
  "tool": "planfix_task_get",
  "arguments": {
    "task_id": 12345,
    "fields": "id,name,description,assignees,endDateTime,status,processId"
  }
}
```

Для readback чек-листа и комментариев явно запросите поля, иначе список может содержать только ID:

```json
{"tool":"planfix_task_checklist_get","arguments":{"task_id":12345,"payload":{"fields":"id,name,isDone"}}}
{"tool":"planfix_task_comments_list","arguments":{"task_id":12345,"payload":{"fields":"id,description","typeList":"Comments"}}}
```

`fields` — необязательный список через запятую: имена системных полей Planfix и/или ID кастомных полей. Без него сохраняется прежний запрос; выбранные значения читает сам Planfix, а AI должен сравнить фактический ответ, не предполагать успех.

## Безопасность

Некоторые инструменты изменяют данные в Planfix. Для проверки используйте тестовый аккаунт или рабочее пространство, где не страшно создать тестовые записи.

Токены храните в переменных окружения, OS keyring или настройках MCP-клиента вне Git. Не добавляйте токены в README, issue, логи или screenshots.

## Документация

- [Glama MCP server listing](https://glama.ai/mcp/servers/AndreiSVetvit/kotelkin-planfix-mcp)
- [Руководство пользователя](docs/USER_GUIDE_RU.md)
- [User Guide](docs/USER_GUIDE.md)
- [English README](README_EN.md)
- [Чеклист перед публикацией](docs/PUBLIC_RELEASE_CHECKLIST_RU.md)
- [Public Release Checklist](docs/PUBLIC_RELEASE_CHECKLIST.md)
- [Planfix REST Docs Alignment](DOCS_ALIGNMENT.md)
- [Security Policy](SECURITY.md)
- [Contributing](CONTRIBUTING.md)

## Автор

Андрей Котелкин — бизнес-аналитик и интегратор ПланФикс, автор канала [«Обзор ПланФикс»](https://www.youtube.com/@planfix8958).

- [Сайт 1planfix.ru](https://1planfix.ru/): услуги по внедрению, настройке и интеграциям ПланФикс.
- [Официальный MCP Planfix и чем он отличается от этого проекта](https://1planfix.ru/mcp/index.html).
- [Интеграции и API ПланФикс](https://1planfix.ru/services/integracii-api-planfix.html): если нужен разбор обмена данными для вашей задачи.

## Статус

Версия пакета и документации — `v0.1.4`; этот maintenance-релиз продолжает опубликованный baseline `v0.1.3`. См. [релизы и release notes](https://github.com/AndreiSVetvit/kotelkin-planfix-mcp/releases) и [roadmap](ROADMAP.md).

## Лицензия

MIT
