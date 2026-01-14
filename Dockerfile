FROM python:3.12-slim

# Evitar buffers y errores de encoding
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Directorio de trabajo
WORKDIR /app

# Copiar dependencias
COPY requirements.txt .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código
COPY src ./src

# Exponer el puerto de FastAPI
EXPOSE 8000

# Comando de arranque
CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
