\# Contenedor Docker – Generador de Imagen JPG en C



\## Descripción



Contenedor Docker que compila y ejecuta un programa en lenguaje C capaz de

generar una imagen en formato JPG (640x480 px, gradiente RGB).

Se basa en Ubuntu 22.04 y usa libjpeg para la codificación.



\## Estructura

contenedor-c/

├── Dockerfile

├── Makefile

├── Readme.md

└── src/

└── genera\_imagen.c



Las siguientes carpetas se crean automáticamente al compilar:

├── bin/      ← ejecutable compilado

├── obj/      ← archivos objeto

└── output/   ← imagen JPG generada



\## Pre-requisitos



\- Docker Desktop instalado y en ejecución.



\## Paso 1 – Construir la imagen



```powershell

cd contenedor-c

docker build -t generador\_jpg .

```



\## Paso 2 – Ejecutar el contenedor



```powershell

docker run -ti --rm -v "${PWD}:/usr/src/app" generador\_jpg

```



La imagen se guarda en output/imagen\_generada.jpg



\## Comandos útiles



```powershell

\# Limpiar archivos compilados

docker run --rm -v "${PWD}:/usr/src/app" generador\_jpg make clean



\# Entrar al contenedor interactivamente

docker run -ti --rm -v "${PWD}:/usr/src/app" generador\_jpg /bin/bash



\# Eliminar la imagen

docker rmi generador\_jpg

```



\## ¿Qué genera el programa?



| Parámetro  | Valor          |

|------------|----------------|

| Formato    | JPEG           |

| Resolución | 640 x 480 px   |

| Calidad    | 90%            |

| Contenido  | Gradiente RGB  |

| Biblioteca | libjpeg        |

