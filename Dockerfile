FROM python:3.12-slim

WORKDIR /app
COPY backend/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY backend/ ./backend/
WORKDIR /app/backend
ENV PYTHONUNBUFFERED=1
CMD sh -c "gunicorn --bind 0.0.0.0:${PORT:-5000} app:app"
