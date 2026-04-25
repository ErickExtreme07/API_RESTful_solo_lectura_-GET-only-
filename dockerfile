# Usamos una imagen ligera de Python
FROM python:3.11-slim

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiamos los archivos necesarios
COPY requirements.txt .
COPY app.py .

# Instalamos dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Comando para ejecutar la app apenas inicie el contenedor
CMD ["python", "app.py"]
