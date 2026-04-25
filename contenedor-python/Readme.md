# Contenedor Docker – Generador de Gráfico PNG en Python

## Descripción

Contenedor Docker que ejecuta un script Python 3 para generar un gráfico estadístico de temperatura simulada (24 horas) en formato PNG. Es el contenedor adicional propuesto, diferente al contenedor C tanto en lenguaje como en funcionalidad.

## Diferencias respecto al contenedor inicial

| Característica | Contenedor C | Contenedor Python |
|---|---|---|
| Lenguaje | C | Python 3 |
| Formato salida | JPG | PNG |
| Tipo de imagen | Gradiente de color | Gráfico estadístico |
| Dependencia | libjpeg | matplotlib, numpy |
| Compilación | Sí (gcc) | No (interpretado) |

## Estructura

```
contenedor-python/
├── Dockerfile
├── Readme.md
└── src/
    └── genera_grafico.py
```

## Pre-requisitos

- Docker Desktop instalado y en ejecución.

## Paso 1 – Construir la imagen

```powershell
cd contenedor-python
docker build -t generador_png .
```

## Paso 2 – Ejecutar el contenedor

```powershell
docker run -ti --rm -v "${PWD}:/usr/src/app" generador_png
```

La imagen se guarda en `output/grafico_temperatura.png`

## Comandos útiles

```powershell
# Entrar al contenedor interactivamente
docker run -ti --rm -v "${PWD}:/usr/src/app" generador_png /bin/bash

# Eliminar la imagen
docker rmi generador_png
```

## ¿Qué genera el script?

| Parámetro | Valor |
|---|---|
| Formato | PNG |
| Contenido | Gráfico de temperatura 24 horas |
| Bibliotecas | matplotlib, numpy |