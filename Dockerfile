# Usa una imagen base oficial de Python liviana
FROM python:3.10-slim

# Establece el directorio de trabajo en el contenedor
WORKDIR /app

# Copia el archivo de requerimientos (que está en la misma carpeta render_deploy)
COPY requirements.txt .

# Instala las dependencias necesarias
RUN pip install --no-cache-dir -r requirements.txt

# Copia los archivos de la aplicación al contenedor
COPY app.py .
COPY templates/ ./templates/
COPY best_model_pipeline.joblib .

# Expone el puerto 5000 para uso local
EXPOSE 5000

# Define la variable de entorno para Flask
ENV FLASK_APP=app.py

# Comando para ejecutar la aplicación usando Gunicorn.
# Usa ${PORT:-5000} para adaptarse al puerto de Render ($PORT) o por defecto al 5000 en local.
CMD gunicorn --bind 0.0.0.0:${PORT:-5000} app:app
