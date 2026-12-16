# ai-ops-factory

Лабораторная работа: многоагентный конвейер тестирования PyTorch-операторов.

## Установка

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Запуск тестов

```bash
pytest --cov=src --cov-report=xml --cov-report=term-missing
```

Порог покрытия — 80% (см. `pipeline.sh`, этап аудита).

## Docker

Сборка образа:

```bash
docker build -t ai-ops-factory .
```

Запуск тестов в контейнере:

```bash
docker run --rm ai-ops-factory
```

## Конвейер

```bash
bash pipeline.sh
```
