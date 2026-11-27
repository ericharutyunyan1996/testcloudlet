FROM python:3.13-slim
WORKDIR /app
RUN pip install --no-cache-dir flask==3.1.* "psycopg[binary]==3.2.*" gunicorn==23.*
COPY app.py ./
COPY static ./static
EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "app:app"]
