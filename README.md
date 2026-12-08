# BMSTU Forum

Учебный форум для студентов Бауманки.

## Запуск

При первом запуске скопируйте `.env.example` в `.env.docker`. Если файл уже есть, добавьте только недостающие переменные из примера.

```bash
test -f .env.docker || cp .env.example .env.docker
docker compose up --build -d --wait
docker compose exec web python manage.py fill_db 10
```

[Сайт](http://localhost/) работает через nginx и два воркера Gunicorn. Последняя команда добавляет примеры для проверки, её удобно выполнить на пустой базе. Для полного объёма используйте `fill_db 10001`. Администратора можно создать командой `docker compose exec web python manage.py createsuperuser`.

- [MailDev](http://localhost:1080/) показывает письма о новых ответах.
- [Отдельное WSGI-приложение](http://localhost:8081/?tag=python) показывает параметры GET и POST.
- [sample.html](http://localhost/sample.html) отдаётся напрямую через nginx. Аватары доступны по `/uploads/`.

Пример POST для отдельного WSGI-приложения.

```bash
curl -d 'answer=hello&answer=world' 'http://localhost:8081/?tag=python'
```

## Замеры

Apache Benchmark в сети Compose, 1500 запросов с 10 одновременными соединениями на сценарий. Во всех пяти случаях размер тела ответа 1024 байта, сжатие при замере отключено. Кэш прогрет перед пятым замером.

| Сценарий | Запросов в секунду |
| --- | ---: |
| Статика через nginx | 17 301,64 |
| Статика через Gunicorn | 9 297,25 |
| Динамика напрямую через Gunicorn | 9 181,39 |
| Динамика через nginx без кэша | 6 643,61 |
| Динамика через nginx с кэшем | 17 508,43 |

Статика через nginx отдавалась примерно в 1,88 раза быстрее динамического WSGI-ответа напрямую через Gunicorn. Кэш nginx увеличил пропускную способность примерно в 2,64 раза по сравнению с запросом через тот же прокси без кэша. Кэш включён только для тестового маршрута `/benchmark/cached/`.

Повторный замер из корня проекта.

```bash
sh benchmarks/run.sh
```

[Вывод Apache Benchmark](benchmarks/results.txt)
