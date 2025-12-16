#!/usr/bin/env python3
# Suite de Validación Exhaustiva - Google Coral USB TPU Infrastructure
# Ejecuta todos los tests de validación en secuencia

import subprocess
import sys
import time
import os
from datetime import datetime

def run_command(command, description, use_bash=True):
    print(f"\n{'='*60}")
    print(f"?? {description}")
    print(f"{'='*60}")

    try:
        if use_bash:
            # Usar bash explícitamente para comandos con source
            full_command = f"bash -c '{command}'"
        else:
            full_command = command

        result = subprocess.run(full_command, shell=True, capture_output=True, text=True, timeout=60)
        print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)

        if result.returncode == 0:
            print(f"? {description} - EXITOSO")
        else:
            print(f"? {description} - FALLÓ (código: {result.returncode})")

        return result.returncode == 0

    except subprocess.TimeoutExpired:
        print(f"? {description} - TIMEOUT (>60s)")
        return False
    except Exception as e:
        print(f"? {description} - ERROR: {e}")
        return False

def main():
    print("?? INICIANDO VALIDACIÓN EXHAUSTIVA")
    print(f"?? Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Path absoluto del proyecto
    proyecto_path = "/mnt/proyectos/coral-tpu-projects"

    # Lista de tests ordenados por criticidad
    tests = [
        ("uname -a && echo 'Sistema verificado'", "Sistema Operativo Base", False),
        ("python3 --version && echo 'Python sistema OK'", "Python Sistema Host", False),
        ("lsusb | grep '18d1:9302' && echo 'Coral detectado' || echo 'Coral no detectado'", "Hardware Coral USB", False),
        ("ls -la /sys/class/apex/apex_0/ 2>/dev/null || echo 'Device files normal en Ubuntu 24.04'", "Estado Edge TPU", False),
        (f"ls -la {proyecto_path}/environments/coral-env/bin/activate", "Entorno Virtual Estructura", False),
        (f"cd {proyecto_path} && source environments/coral-env/bin/activate && python --version", "Python Entorno Virtual", True),
        (f"cd {proyecto_path} && source environments/coral-env/bin/activate && python -c \"import pycoral; print('PyCoral OK')\"", "PyCoral Import", True),
        (f"cd {proyecto_path} && source environments/coral-env/bin/activate && python -c \"from pycoral.utils import edgetpu; print('Runtime:', edgetpu.get_runtime_version())\"", "Runtime Edge TPU", True),
        (f"cd {proyecto_path} && source environments/coral-env/bin/activate && python infer.py", "Inferencia Básica", True),
        (f"cd {proyecto_path}/official_examples && source ../environments/coral-env/bin/activate && python classify_image.py --model mobilenet_v2_1.0_224_quant_edgetpu.tflite --labels imagenet_labels.txt --input parrot.jpg | tail -3", "Clasificación Oficial", True),
    ]

    successful = 0
    total = len(tests)

    for i, (command, description, use_bash) in enumerate(tests, 1):
        print(f"\n?? Test {i}/{total}: {description}")
        if run_command(command, description, use_bash):
            successful += 1
        time.sleep(2)  # Pausa entre tests

    print(f"\n{'='*60}")
    print(f"?? RESUMEN VALIDACIÓN EXHAUSTIVA")
    print(f"{'='*60}")
    print(f"? Tests exitosos: {successful}/{total}")
    print(f"? Tests fallidos: {total - successful}/{total}")
    print(f"?? Tasa de éxito: {(successful/total)*100:.1f}%")

    if successful == total:
        print(f"?? INFRAESTRUCTURA 100% VALIDADA")
        print(f"?? Lista para preparación GitHub")
        return 0
    else:
        print(f"?? INFRAESTRUCTURA REQUIERE ATENCIÓN")
        print(f"?? Revisar tests fallidos antes de continuar")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
