FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src \
    APP_HOST=0.0.0.0 \
    APP_PORT=8000 \
    APP_RELOAD=0

WORKDIR /app

# Встановлення залежностей окремим шаром для кешування.
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

# Копіюємо вихідний код застосунку.
COPY src/ ./src/

# Створюємо непривілейованого користувача.
RUN groupadd --system app \
    && useradd --system --gid app --home-dir /app --no-create-home app \
    && chown -R app:app /app

USER app

EXPOSE 8000

CMD ["python", "-m", "app"]
