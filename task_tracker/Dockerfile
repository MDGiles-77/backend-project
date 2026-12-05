FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV FLASK_APP="task_tracker:create_app"
CMD ["sh", "-c", "gunicorn", 'task_tracker:create_app()', "--bind", "0.0.0.0:${PORT:-5000}"]