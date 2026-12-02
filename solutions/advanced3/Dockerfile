FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir uv

# Install dependencies first, so this layer is cached when only the code changes
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen

COPY main.py database.py model.pkl ./

EXPOSE 8080

CMD [".venv/bin/uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
