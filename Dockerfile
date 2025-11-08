FROM python:3.14-slim


RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libjpeg-dev \
    zlib1g-dev \
    gcc \
 && rm -rf /var/lib/apt/lists/*


WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1


COPY requirements.txt .
RUN pip install --upgrade pip setuptools wheel \
 && pip install --no-cache-dir -r requirements.txt


RUN useradd --create-home appuser


COPY . /app
RUN mkdir -p /app/staticfiles && chown -R appuser:appuser /app


COPY ./entrypoint.sh /app/entrypoint.sh
RUN chmod +x /app/entrypoint.sh && chown appuser:appuser /app/entrypoint.sh


USER appuser


EXPOSE 8000

ENTRYPOINT ["/app/entrypoint.sh"]
CMD ["gunicorn", "price_agg.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3", "--log-level", "info"]
