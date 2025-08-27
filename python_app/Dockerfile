# Dockerfile
FROM python:3.12-slim

# Evita prompts interativos
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PYTHONPATH=/app

WORKDIR /app

# Dependências do sistema (se precisar compilar algo no futuro)
RUN apt-get update -y && apt-get install -y --no-install-recommends \
    build-essential \
 && rm -rf /var/lib/apt/lists/*

# Instala dependências Python
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copie o código (para builds reprodutíveis em CI)
COPY . .

# Comando padrão (pode ser sobrescrito)
CMD ["pytest"]
