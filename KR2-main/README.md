# Контрольная работа №2 (FastAPI)

В проекте каждое задание вынесено в отдельную папку.

## Структура

- `task_3_1/app.py` — создание пользователя (`POST /create_user`)
- `task_3_2/app.py` — продукты (`GET /product/{product_id}`, `GET /products/search`)
- `task_5_1/app.py` — базовая cookie-аутентификация (`POST /login`, `GET /user`)
- `task_5_2/app.py` — cookie с подписью (`POST /login`, `GET /profile`)
- `task_5_3/app.py` — сессия с динамическим временем жизни (`POST /login`, `GET /profile`)
- `task_5_4/app.py` — работа с заголовками (`GET /headers`)
- `task_5_5/app.py` — переиспользование модели заголовков (`GET /headers`, `GET /info`)

## Установка

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Запуск любого задания

Пример для задания `3.1`:

```bash
uvicorn task_3_1.app:app --reload
```

Для других заданий меняется только модуль:

- `task_3_2.app:app`
- `task_5_1.app:app`
- `task_5_2.app:app`
- `task_5_3.app:app`
- `task_5_4.app:app`
- `task_5_5.app:app`

## Примеры проверок

### 3.1

```bash
curl -X POST "http://127.0.0.1:8000/create_user" ^
  -H "Content-Type: application/json" ^
  -d "{\"name\":\"Alice\",\"email\":\"alice@example.com\",\"age\":30,\"is_subscribed\":true}"
```

### 3.2

```bash
curl "http://127.0.0.1:8000/product/123"
curl "http://127.0.0.1:8000/products/search?keyword=phone&category=Electronics&limit=5"
```

### 5.1 / 5.2 / 5.3

Сначала логин:

```bash
curl -i -c cookies.txt -X POST "http://127.0.0.1:8000/login" ^
  -H "Content-Type: application/json" ^
  -d "{\"username\":\"user123\",\"password\":\"password123\"}"
```

Потом защищенный маршрут:

```bash
curl -i -b cookies.txt "http://127.0.0.1:8000/user"
curl -i -b cookies.txt "http://127.0.0.1:8000/profile"
```

### 5.4 / 5.5

```bash
curl "http://127.0.0.1:8000/headers" ^
  -H "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)" ^
  -H "Accept-Language: en-US,en;q=0.9,es;q=0.8"
```

```bash
curl -i "http://127.0.0.1:8000/info" ^
  -H "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)" ^
  -H "Accept-Language: en-US,en;q=0.9,es;q=0.8"
```
