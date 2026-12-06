# expense-api

## Что это
expense-api - это учебный api для учёта расходов.Он умеет вести учет расходов , принимает расходы (категория и сумма), проверяет данные, отдаёт список расходов

## Технологии
В expense-api применяются технологии FastAPI , pydantic , Docker , python , PostgreSQL , Git

## Запуск
1. Скачать репозиторий:
```
git clone https://github.com/ZenchinAlex/expense-api.git
```

2. Создать виртуальное окружение 
```
python -m venv .venv
```
3. Включить виртуальное окружение
```
.venv/Scripts/Activate.ps1
```
4. Поставить библиотеки из файла
```
pip install -r requirements.txt
```
5. Создать .env с тремя переменными: POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_DB

6. Поднять базу
```
docker compose up -d
```

7. Создать таблицу - Подождите 5–10 секунд после запуска базы
```
python create_table.py
```

8. Запустить сервер
```
uvicorn main:app --reload
```

## Эндпоинты
- GET /health — проверка, что сервер работает; возвращает {"status": "ok"}
- GET /expenses — возвращает пользователю список всех расходов которые есть в таблице expenses
- POST /expenses — принимает расходы от пользователя в два поля category и amount, после расход добавляется в таблицу expenses. Если поля неверного типа - то сервер вернёт ошибку 422

## Статус 
Расходы хранятся в PostgreSQL (таблица expenses, том pgdata) и сохраняются после перезапуска.