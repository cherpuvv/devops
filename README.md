# DevOps: FastAPI + Docker + GitHub Actions

Учебный проект: небольшой HTTP-сервис на FastAPI, контейнеризация с Docker Compose и автоматическая проверка через GitHub Actions.

## Возможности API

- `GET /` — возвращает информацию о сервисе и ссылки на документацию.
- `GET /health` — возвращает `{"status": "ok"}`; используется для проверки состояния контейнера.

Интерактивная документация FastAPI доступна по адресу `/docs`.

## Структура проекта

```text
.
├── app/
│   ├── __init__.py
│   └── main.py
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── first-check.yml
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

Файлы и workflow из предыдущего задания сохранены.

## Запуск локально без Docker

Рекомендуется Python 3.12 или новее.

```bash
python -m venv .venv
```

Активация виртуального окружения:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**
```bash
source .venv/bin/activate
```

Установка зависимостей и запуск:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

После запуска:

- API: http://127.0.0.1:8000/
- Healthcheck: http://127.0.0.1:8000/health
- Swagger UI: http://127.0.0.1:8000/docs

## Запуск через Docker Compose

Из корневой папки проекта:

```bash
docker compose config --quiet
docker compose up --build -d
docker compose ps
```

Проверка эндпоинтов:

```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/health
```

Остановка:

```bash
docker compose down
```

Compose выполняет healthcheck через эндпоинт `/health`. Для изменения внешнего порта можно задать переменную `APP_PORT`; по умолчанию используется порт `8000`.

## CI через GitHub Actions

Workflow находится в `.github/workflows/ci.yml` и запускается:

- при push в ветку `main`;
- при создании или обновлении Pull Request в `main`;
- вручную через **Actions → FastAPI CI → Run workflow**.

Этапы CI:

1. Получение исходного кода.
2. Проверка конфигурации командой `docker compose config --quiet`.
3. Сборка Docker-образа.
4. Запуск контейнера с ожиданием успешного healthcheck.
5. Smoke-тесты эндпоинтов `/` и `/health`.
6. Остановка контейнеров и очистка ресурсов.

Для workflow достаточно разрешения `contents: read`. Секреты и база данных проекту не требуются.

## Проверка результата

Успешный запуск CI отображается зелёной галочкой во вкладке **Actions** репозитория.
