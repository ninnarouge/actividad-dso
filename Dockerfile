FROM python:3.11-slim
WORKDIR /app
COPY hola.py .
CMD ["python", "hola.py"]
