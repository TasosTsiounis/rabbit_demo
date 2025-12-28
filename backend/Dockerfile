FROM python:3.12-slim

RUN pip install --no-cache-dir uv

WORKDIR /app

#cache friendly
COPY pyproject.toml uv.lock ./ 

RUN uv sync --frozen

COPY . .

CMD ["uv", "run", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
