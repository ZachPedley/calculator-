FROM docker.io/library/python:3.11-slim
WORKDIR /app
COPY calculator.py .
COPY batch_calculator.py .
COPY batch_runner.py .
COPY test_batch_calculator.py .
COPY test_calculator.py .
CMD ["python", "test_batch_calculator.py"]
