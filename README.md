# coral-tpu-projects

## ?? Descripcion del proyecto
Este proyecto documenta la instalacion y configuracion de la Coral USB Accelerator (Edge TPU de Google) en un entorno Ubuntu 24 Desktop, utilizando un notebook HP Pavilion Gaming Laptop 15-ec0xxx con procesador AMD Ryzen 7.

La guia esta orientada a personas interesadas en la experimentacion con inteligencia artificial y hardware acelerado, especialmente en contextos educativos STEAM. Se promueve el aprendizaje accesible, la documentacion clara y la validacion tecnica paso a paso.

---

## ?? Hardware utilizado
- Notebook HP Pavilion Gaming Laptop 15-ec0xxx
- Procesador AMD Ryzen 7
- Sistema operativo: Ubuntu 24 Desktop
- Dispositivo: Coral USB Accelerator (Edge TPU de Google)

---

## ?? Estructura del repositorio
- `src/`: scripts y codigo fuente para pruebas
- `docs/`: documentacion tecnica y pedagogica
- `tests/`: pruebas basicas de funcionamiento
- `models/`: modelos de ejemplo para inferencia
- `setup/`: instrucciones y scripts de instalacion

---

## ?? Requisitos
- Coral USB Accelerator
- Ubuntu 24 Desktop actualizado
- Python 3.9 (Mandatorio): usare venv para separar las versiones segun el proyecto
- Librerias recomendadas:
  - `pycoral`
  - `tensorflow-lite`
  - `numpy`
  - `pip`, `virtualenv`

---

## ?? Instalacion
1. Conecta el Coral USB Accelerator a un puerto USB.
2. Instala los paquetes necesarios desde el repositorio oficial de Coral.
3. Crea un entorno virtual con Python y activa las dependencias.
4. Ejecuta los scripts de prueba para validar la instalacion.

---

## ?? Uso basico
Se incluyen pruebas de concepto para verificar el funcionamiento del Coral USB Accelerator:
- Deteccion de dispositivos conectados
- Inferencia con modelos de ejemplo
- Medicion de tiempos de respuesta

---

## ?? Contribucion
Este proyecto esta abierto a mejoras, documentacion adicional y ejemplos educativos. Puedes contribuir:
- Proponiendo mejoras en los scripts
- Documentando nuevas pruebas o modelos
- Reportando errores o incompatibilidades

---

## ?? Licencia
Este proyecto se distribuye bajo la licencia MIT (por confirmar). Se promueve el uso libre y educativo del contenido.
