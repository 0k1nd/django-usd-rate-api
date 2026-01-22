# django-usd-rate-api

Небольшое Django-приложение, которое предоставляет HTTP‑эндпойнт /get-current-usd/ для получения актуального курса доллара к рублю из внешнего API в формате JSON. При каждом запросе сервис обращается к стороннему источнику курса с паузой не менее 10 секунд между обновлениями и сохраняет результат в базе данных. В ответе возвращаются текущий курс и 10 последних запросов с отметками времени. Проект реализован как тестовое задание

## Запуск проекта и основные команды

### Запуск приложения

Поднять все сервисы (Django, Postgres, Redis, Celery, Celery Beat):

```bash
cp example.env .env
````

```bash
docker compose up --build
````

Создание суперюзера(админа):
```bash
docker exec -it <CONTAINER ID> uv run python manage.py createsuperuser
````

Приложение будет доступно по адресам:
- API: http://127.0.0.1:8000/api/get-current-usd/
- Swagger UI: http://127.0.0.1:8000/api/docs/
- Django admin: http://127.0.0.1:8000/admin/

### Тесты

Запуск всех тестов:
```bash
docker exec -it <CONTAINER ID> uv run pytest
````

Запуск тестов с отчётом покрытия:
```bash
docker exec -it <CONTAINER ID> uv run pytest --cov=apps.rates --cov-report=term-missing
````

### Полезные команды

Зайти в контейнер web:
```bash
docker exec -it <CONTAINER ID> sh
````

Выполнить любую команду manage.py:
```bash
docker exec -it <CONTAINER ID> uv run python manage.py <command>
````
