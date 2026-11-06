# BMSTU Forum

Учебный форум для студентов Бауманки.

## Запуск

Откройте `public/index.html` в браузере. Статика и Bootstrap лежат в `public/static/`.

Можно открыть макеты через локальный сервер.

```bash
python3 -m http.server 8000 --directory public
```

Перейдите на [localhost:8000](http://localhost:8000/).

## Страницы

- `index.html` и `hot.html` - новые и популярные вопросы.
- `tag.html` - вопросы по тегу.
- `question.html` - вопрос и ответы.
- `ask.html` - новый вопрос.
- `login.html` и `signup.html` - вход и регистрация.
- `profile.html` - настройки профиля.
- `base.html` - общая структура страницы.
