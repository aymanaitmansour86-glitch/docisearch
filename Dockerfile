FROM node:22-slim AS interface
WORKDIR /app
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

FROM python:3.13-slim
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends tesseract-ocr tesseract-ocr-fra && rm -rf /var/lib/apt/lists/*
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ src/
COPY --from=interface /app/dist frontend/dist
EXPOSE 8000
CMD ["uvicorn", "docusearch.api:app", "--app-dir", "src", "--host", "0.0.0.0", "--port", "8000"]
