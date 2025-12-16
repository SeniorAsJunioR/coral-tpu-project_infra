Estructura de Directorios Base ($PROYECTOS)

/mnt/proyectos/
+-- .caches/
|     +-- pip/
|     +-- python/
+-- coral-tpu-projects/
+-- otros-proyectos/

Variable global: export PROYECTOS=/mnt/proyectos

Redirección de caches:

PIP_CACHE_DIR=$PROYECTOS/.caches/pip

PYTHONPYCACHEPREFIX=$PROYECTOS/.caches/python



Estructura de Proyecto Especico para GitHub
Para un proyecto

$PROYECTOS/coral-usb/
+-- docs/
+-- src/
+-- scripts/
+-- tests/
+-- models/
+-- data/
¦   +-- raw/
¦   +-- processed/
+-- README.md
+-- .gitignore
+-- requirements.txt
+-- Makefile

