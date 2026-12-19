# Відкат 0.1.1 на 0.1.0

## Що сталось

19 грудня 2026 року під час запуску v0.1.1 без APP_ENV застосунок завершився помилкою.

Команда запуску:

```bash
docker run --rm -p 8000:8000 ghcr.io/eduardst-coder/lost-and-found-system:v0.1.1
```

Повний журнал помилки:

```text
Стартує Starter Service, оточення
INFO:     Started server process [1]
INFO:     Waiting for application startup.
ERROR:    Traceback (most recent call last):
  File "/usr/local/lib/python3.12/site-packages/starlette/routing.py", line 661, in lifespan
    async with self.lifespan_context(app) as maybe_state:
               ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/contextlib.py", line 210, in __aenter__
    return await anext(self.gen)
           ^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/fastapi/routing.py", line 265, in merged_lifespan
    async with nested_context(app) as maybe_nested_state:
               ^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/contextlib.py", line 210, in __aenter__
    return await anext(self.gen)
           ^^^^^^^^^^^^^^^^^^^^^
  File "/app/src/app/config.py", line 42, in lifespan
    raise RuntimeError(
RuntimeError: Змінна оточення APP_ENV не задана. Сервіс не стартує без неї: задайте APP_ENV в оточенні контейнера, наприклад APP_ENV=local.

ERROR:    Application startup failed. Exiting.
```

## Як зрозуміли

Ключовий рядок журналу:

```text
RuntimeError: Змінна оточення APP_ENV не задана. Сервіс не стартує без неї: задайте APP_ENV в оточенні контейнера, наприклад APP_ENV=local.
```

Причину визначено за повідомленням RuntimeError під час ініціалізації застосунку. Окремий час діагностики не вимірювався.

## Що зробили

Для відновлення використали попередню стабільну версію:

```bash
docker run -d --rm --name rollback-v010 -p 8000:8000 ghcr.io/eduardst-coder/lost-and-found-system:v0.1.0
curl -i http://127.0.0.1:8000/health
```

Отримана відповідь:

```json
{"status":"ok","version":"0.1.0"}
```

Час початку інциденту: 12:20:49.

Час відновлення: 12:22:18.

Загальний час відновлення: 89 секунд, приблизно 1,48 хвилини.

## Що далі

Правильний запуск версії v0.1.1:

```bash
docker run -d --rm --name v011-production -p 8000:8000 -e APP_ENV=production ghcr.io/eduardst-coder/lost-and-found-system:v0.1.1
curl -i http://127.0.0.1:8000/health
```

Перевірена відповідь:

```json
{"status":"ok","version":"0.1.1"}
```

У README наведено команду запуску v0.1.1 із APP_ENV=production.

## Що зробили б інакше

Перед публікацією релізу перевіряли б не лише автоматичні тести, а й фактичний запуск контейнера з production-конфігурацією. У Release Notes окремо наголошували б на обов'язковій змінній APP_ENV. Також додали б інтеграційну перевірку запуску контейнера в CI.
