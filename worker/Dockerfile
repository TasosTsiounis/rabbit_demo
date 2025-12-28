FROM python:3.12-slim

RUN pip install --no-cache-dir uv

WORKDIR /app

COPY pyproject.toml uv.lock ./

RUN rm -rf .venv

RUN uv sync --frozen

COPY . .

CMD ["uv", "run", "python", "worker.py"]
