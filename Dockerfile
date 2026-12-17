FROM python:3.11-slim

ENV PYTHONDONWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]

# docker build -f Dockerfile -t task-tracker-api .
# docker run -d -p 8000:8000 task-tracker-api
# http://localhost:8000/docs
