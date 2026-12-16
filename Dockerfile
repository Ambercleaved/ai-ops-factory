FROM pytorch/pytorch:2.15.0-cuda13.2-cudnn9-runtime

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY pyproject.toml ./
COPY src/ ./src/
COPY tests/ ./tests/

CMD ["pytest", "--cov=src", "--cov-report=xml", "--cov-report=term-missing"]
