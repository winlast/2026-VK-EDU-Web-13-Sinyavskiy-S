# BMSTU Forum

Учебный форум для студентов Бауманки. На этом этапе страницы Django показывают данные-заглушки.

## Запуск через Docker

При первом запуске скопируйте `.env.example` в `.env`.

```bash
cp .env.example .env
docker compose up --build
```

## Локальный запуск

Нужен Python 3.12. Если `.env` уже создан, повторно копировать его не нужно.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

Сайт откроется на [localhost:8000](http://localhost:8000/). Чтобы проверить шапку после входа, создайте пользователя командой `python manage.py createsuperuser` и войдите через `/admin/`.

## Страницы

- `/` и `/hot/` - новые и популярные вопросы.
- `/tag/python/` - вопросы по тегу.
- `/question/1/` - вопрос и ответы.
- `/ask/`, `/login/`, `/signup/` и `/profile/` - страницы форм.
