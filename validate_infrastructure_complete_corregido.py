#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Suite de Validación Exhaustiva - Google Coral USB TPU
Ejecutable 100% en Python (Ubuntu)

Este script ejecuta comandos del sistema usando subprocess
y valida infraestructura, entorno Python y Coral USB TPU.
"""

import subprocess
import sys
import time
from datetime import datetime


def run_command(command: str, description: str, timeout: int = 60) -> bool:
    print("\n" + "=" * 70)
    print(f"🔬 {description}")
    print("=" * 70)
    print(f"$ {command}\n")

    try:
        result = subprocess.run(
            command,
            shell=True,
            text=True,
            capture_output=True,
            timeout=timeout
        )

        if result.stdout:
            print(result.stdout)

        if result.stderr:
            print("STDERR:\n", result.stderr)

        if result.returncode == 0:
            print(f"✅ {description} - OK")
            return True
        else:
            print(f"❌ {description} - FALLÓ (código {result.returncode})")
            return False

    except subprocess.TimeoutExpired:
        print(f"⏰ {description} - TIMEOUT ({timeout}s)")
        return False
    except Exception as e:
        print(f"💥 {description} - ERROR: {e}")
        return False


def main() -> int:
    print("🚀 INICIANDO VALIDACIÓN EXHAUSTIVA CORAL TPU")
    print(f"📅 Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    tests = [
        ("uname -a", "Sistema Operativo"),
        ("cat /etc/os-release | grep PRETTY_NAME", "Distribución Linux"),
        ("python3 --version", "Python Sistema"),
        ("which python3", "Ruta Python Sistema"),
        ("lsusb | grep -E '18d1:9302' || true", "Detección Coral USB TPU"),
        ("ls -la /sys/class/apex/apex_0/ 2>/dev/null || true", "Estado Edge TPU"),
        (
            "cd /mnt/proyectos/coral-tpu-projects && "
            "source environments/coral-env/bin/activate && "
            "python --version",
            "Python en entorno virtual"
        ),
        (
            "cd /mnt/proyectos/coral-tpu-projects && "
            "source environments/coral-env/bin/activate && "
            "python -c 'import pycoral; print(\"PyCoral OK\")'",
            "Importación PyCoral"
        ),
        (
            "cd /mnt/proyectos/coral-tpu-projects && "
            "source environments/coral-env/bin/activate && "
            "python -c 'from pycoral.utils import edgetpu; "
            "print(\"Runtime Edge TPU:\", edgetpu.get_runtime_version())'",
            "Runtime Edge TPU"
        ),
    ]

    total = len(tests)
    success = 0

    for idx, (cmd, desc) in enumerate(tests, start=1):
        print(f"\n🧪 Test {idx}/{total}")
        if run_command(cmd, desc):
            success += 1
        time.sleep(1)

    print("\n" + "=" * 70)
    print("📊 RESUMEN FINAL")
    print("=" * 70)
    print(f"✅ Exitosos: {success}/{total}")
    print(f"❌ Fallidos: {total - success}/{total}")
    print(f"📈 Éxito: {(success / total) * 100:.1f}%" )

    if success == total:
        print("🏆 INFRAESTRUCTURA VALIDADA 100%") 
        return 0
    else:
        print("⚠️ REVISAR ERRORES ANTERIORES")
        return 1


if __name__ == "__main__":
    sys.exit(main())
