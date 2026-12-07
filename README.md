# BMSTU Forum

Учебный форум для студентов Бауманки. Вопросы, ответы, теги и оценки хранятся в PostgreSQL.

## Запуск через Docker

При первом запуске скопируйте `.env.example` в `.env.docker`. В этом файле задайте `SECRET_KEY` и `POSTGRES_PASSWORD` перед сборкой.

```bash
cp .env.example .env.docker
docker compose up --build -d
```

Сайт доступен на [localhost:8000](http://localhost:8000/). Миграции применяются при запуске. Данные и аватары сохраняются в томах Compose.

Для проверки на небольшой базе выполните первую команду. Вторая создаёт пользователя для входа в `/admin/`.

```bash
docker compose exec web python manage.py fill_db 10
docker compose exec web python manage.py createsuperuser
```

`fill_db 10001` заполняет базу до объёма из задания. Команда добавляет записи при каждом запуске.

## Локальный запуск

Скопируйте `.env.example` в `.env.local` и укажите параметры PostgreSQL. Чтобы использовать БД из Compose, выполните `docker compose up -d db`, укажите `DB_HOST=localhost`, `DB_PORT=5433` и те же имя БД, пользователя и пароль, что в `.env.docker`.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Страницы

- `/` и `/hot/` - новые и популярные вопросы.
- `/tag/<название>/` - вопросы по тегу.
- `/question/<id>/` - вопрос и ответы.
- `/ask/`, `/login/`, `/signup/` и `/profile/` - новый вопрос, вход, регистрация и настройки профиля.

Войдите, чтобы опубликовать вопрос или ответ, оценить записи и загрузить аватар. Автор вопроса может отметить один правильный ответ.
