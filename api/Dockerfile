FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml ./
COPY src ./src
COPY api ./api
RUN pip install --no-cache-dir ".[api]"
CMD ["uvicorn", "api.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
