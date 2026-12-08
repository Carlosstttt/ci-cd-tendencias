# Imagen base ligera de Python
FROM python:3.11-slim

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar e instalar dependencias primero (aprovecha la caché de Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del código (app.py)
COPY . .

# Exponer el puerto en el que corre Flask
EXPOSE 5000

# Comando para arrancar la aplicación
CMD ["python", "app.py"]