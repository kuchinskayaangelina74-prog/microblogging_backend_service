# Microblog Service

**Описание проекта**
Корпоративный сервис микроблогов на FastAPI и PostgreSQL для публикации твитов, лайков, подписок и ленты.

**Функционал**
- Работа с твитами, медиафайлами, лайками, подписками и профилями.
- Защита эндпоинтов через `api-key`.

**Технологии**
- Python 3.13, FastAPI, SQLAlchemy (async), PostgreSQL, Docker, Alembic, Pydantic, Swagger.

**Установка и запуск**
1. `git clone https://github.com`
2. `cd microblogging_backend_service`
3. `docker-compose up -d --build`

## Доступ к системе
- API: http://127.0.0
- Документация: http://127.0.0docs

## API-key
- Тестовый ключ: `test`
