**Microblog Service**

**Описание проекта**

Это корпоративный сервис микроблогов, реализованный на Python с использованием FastAPI и PostgreSQL. Приложение позволяет пользователям публиковать твиты, прикреплять к ним медиафайлы, ставить лайки, подписываться на других пользователей и получать персонализированную ленту с твитами отсортированными по популярности.

Проект создан как бэкенд для уже существующего фронтенда, где аутентификация пользователей осуществляется через api-key в HTTP-заголовках.


**Функционал**

***Пользователь может:***

- Создавать твит (POST /api/tweets)
- Удалять свой твит (DELETE /api/tweets/{id})
- Загружать медиафайлы (POST /api/medias)
- Ставить лайк на твит (POST /api/tweets/{id}/likes)
- Убирать лайк с твита (DELETE /api/tweets/{id}/likes)
- Подписываться на пользователя (POST /api/users/{id}/follow)
- Отписываться от пользователя (DELETE /api/users/{id}/follow)
- Получать ленту твитов от подписанных пользователей, отсортированную по популярности (GET /api/tweets и GET /api/tweets/feed)
- Просматривать свой профиль (GET /api/users/me)
- Просматривать профиль любого пользователя (GET /api/users/{id})
- Твит может содержать текст и медиафайлы (картинки).
- Все операции защищены api-key, который передается в заголовках запроса.


**Технологии**

- Python 
- FastAPI — веб-фреймворк
- SQLAlchemy — ORM для работы с базой данных
- PostgreSQL — реляционная база данных
- Docker & Docker Compose — контейнеризация и развёртывание
- Alembic — управление миграциями базы данных
- Pydantic — валидация и сериализация данных
- Swagger / OpenAPI — автодокументация API


**Установка и запуск**

1. Клонируем репозиторий:

    git clone https://gitlab.skillbox.ru/angelina_kuchinskaia/python_advanced_diploma.git

    cd microblog

2. Запускаем контейнеры через Docker Compose:
    docker-compose up -d --build

3. Проверяем статус контейнеров:
    docker-compose ps

4. API будет доступно по адресу: 
    http://127.0.0.1:8000/

5. Документация Swagger:
    http://127.0.0.1:8000/docs


**Настройка пользователей и api-key**

Для тестирования можно использовать ключ test


**Примеры использования через curl**

```bash
1. Создание твита:

curl -X POST "http://127.0.0.1:8000/api/tweets" \
-H "accept: application/json" \
-H "api-key: admin" \
-H "Content-Type: application/json" \
-d '{"tweet_data": "Привет! Это тестовый твит", "tweet_media_ids": []}'

2. Просмотр ленты твитов:

curl -X GET "http://127.0.0.1:8000/api/tweets" \
-H "accept: application/json" \
-H "api-key: test_user"

3. Подписка на пользователя:

curl -X POST "http://127.0.0.1:8000/api/users/1/follow" \
-H "accept: application/json" \
-H "api-key: test_user"

4. Отписка от пользователя:

curl -X DELETE "http://127.0.0.1:8000/api/users/1/follow" \
-H "accept: application/json" \
-H "api-key: test_user"

5. Проверка своего профиля:

curl -X GET "http://127.0.0.1:8000/api/users/me" \
-H "accept: application/json" \
-H "api-key: test_user"
```




