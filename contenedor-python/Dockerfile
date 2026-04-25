# 1. Imagen base estable
FROM ubuntu:22.04

# 2. Configuración de entorno no interactivo
ENV DEBIAN_FRONTEND=noninteractive

# 3. Dependencias: Python 3 + pip + bibliotecas para matplotlib
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    libfreetype6 \
    && rm -rf /var/lib/apt/lists/*

# 4. Instalar bibliotecas Python
RUN pip3 install --no-cache-dir matplotlib numpy

# 5. Directorio de trabajo
WORKDIR /usr/src/app

# 6. Copiar el contenido del proyecto
COPY . .

# 7. Crear carpeta de salida
RUN mkdir -p output

# 8. Ejecutar el script Python al iniciar el contenedor
CMD ["python3", "src/genera_grafico.py"]