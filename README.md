# FastAPI + Docker Konteynerlashtirilgan Vazifalar (TaskFlow) API — Tozaboyev Eldorbek Xamid o'g'li

> **Al-Xorazmiy Vorislari • 10-sinf (1004-guruh) Choraklik Loyiha**

- **Muallif (O'quvchi):** Tozaboyev Eldorbek Xamid o'g'li
- **Yo'nalish:** Advanced Python Back-end va Prompt Engineering (`axvhub.uz/10-sinf-python`)
- **Mavzu:** II-bob · FastAPI — Docker orqali deploy qilish
- **Loyiha turi:** `DYNAMIC`

## Loyiha tavsifi
Docker va docker-compose bilan ishlab chiqarishga tayyor FastAPI TaskFlow mikroservisi: SQLite, healthcheck, priority filter va statistika.

## Fayllar tuzilmasi
- `.env.example`
- `.gitignore`
- `Dockerfile`
- `app/__init__.py`
- `app/config.py`
- `app/main.py`
- `docker-compose.yml`
- `requirements.txt`
- `tests/test_app.py`

## Ishga tushirish (Lokal)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Docker orqali ishga tushirish
```bash
docker compose up --build
```
