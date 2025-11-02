# Dockerfile optimizado para evitar errores al instalar dependencias Python compiladas
FROM python:3.11-slim

# Evitar prompts interactivos
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Instalar dependencias del sistema necesarias para compilar extensiones Python
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    libpq-dev \
    libssl-dev \
    libffi-dev \
    cargo \
    curl \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements primero para aprovechar cache de Docker cuando sea posible
COPY requirements.txt .

# Actualizar pip/setuptools/wheel antes de instalar dependencias
RUN python -m pip install --upgrade pip setuptools wheel

# Intento de instalación de dependencias Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del código
COPY ./src ./src
COPY ./*.py ./
COPY .env.example .env.example

EXPOSE 8000

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]