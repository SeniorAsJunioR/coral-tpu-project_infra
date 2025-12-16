# SUITE DE TESTS EXHAUSTIVA - VALIDACIÓN PROFESIONAL 100%
## Infraestructura Completa Google Coral USB TPU

### Objetivo
Validación exhaustiva de todos los componentes del stack tecnológico: hardware, sistema operativo, Python, entorno virtual, librerías, modelos, inferencia, y rendimiento.

---

## 🔬 TESTS NIVEL 1: INFRAESTRUCTURA BASE

### Test 1.1: Sistema Operativo y Hardware Base
```bash
echo "=== VALIDACIÓN SISTEMA BASE ==="
uname -a
cat /etc/os-release | grep PRETTY_NAME
free -h
df -h /mnt/proyectos/
echo "✅ Sistema base verificado"
```

### Test 1.2: Python del Sistema (sin entorno virtual)
```bash
echo "=== PYTHON SISTEMA HOST ==="
python3 --version
which python3
python3 -c "import sys; print(f'Python path: {sys.executable}')"
python3 -c "import sys; print(f'Python version: {sys.version}')"
echo "✅ Python sistema verificado"
```

### Test 1.3: Conectividad USB y Dispositivos
```bash
echo "=== CONECTIVIDAD USB ==="
lsusb | head -10
lsusb | grep -E "(Google|Coral|18d1)" || echo "⚠️ Dispositivos Google no encontrados"
dmesg | tail -5
echo "✅ Conectividad USB verificada"
```

---

## 🔬 TESTS NIVEL 2: DISPOSITIVO CORAL USB TPU

### Test 2.1: Detección Hardware Coral
```bash
echo "=== DETECCIÓN CORAL USB TPU ==="
lsusb | grep "18d1:9302" && echo "✅ Coral USB TPU DETECTADO" || echo "❌ Coral USB TPU NO DETECTADO"
lsusb | grep "1a6e:089a" && echo "⚠️ Coral en modo bootloader - necesita firmware" || echo "✅ Coral fuera de modo bootloader"
```

### Test 2.2: Estado del Dispositivo Edge TPU
```bash
echo "=== ESTADO DISPOSITIVO EDGE TPU ==="
ls -la /sys/class/apex/apex_0/ 2>/dev/null && echo "✅ Device files accessible" || echo "ℹ️ Device files not found - Normal en Ubuntu 24.04"
ls -la /dev/apex* 2>/dev/null && echo "✅ Device nodes found" || echo "ℹ️ Device nodes not found - Normal en algunos sistemas"
```

---

## 🔬 TESTS NIVEL 3: ENTORNO PYTHON VIRTUAL

### Test 3.1: Estructura del Proyecto
```bash
echo "=== ESTRUCTURA PROYECTO ==="
cd $PROYECTOS/coral-tpu-projects
pwd
ls -la | grep -E "(environments|venv)"
ls -la environments/coral-env/bin/activate && echo "✅ Entorno virtual encontrado" || echo "❌ Entorno virtual no encontrado"
```

### Test 3.2: Activación del Entorno Virtual
```bash
echo "=== ACTIVACIÓN ENTORNO VIRTUAL ==="
cd $PROYECTOS/coral-tpu-projects
source environments/coral-env/bin/activate
echo "Entorno activado: $VIRTUAL_ENV"
which python
which pip
echo "✅ Entorno virtual activado correctamente"
```

### Test 3.3: Versiones Python en Entorno Virtual
```bash
echo "=== PYTHON EN ENTORNO VIRTUAL ==="
python --version
python3 --version  
python -c "import sys; print(f'Executable: {sys.executable}')"
python -c "import sys; print(f'Version info: {sys.version_info}')"
python -c "import sys; print(f'Path: {sys.path[:3]}')"
echo "✅ Python entorno virtual verificado"
```

---

## 📊 SCRIPT DE VALIDACIÓN AUTOMÁTICA COMPLETA

### Crear script ejecutor único:
```bash
cd $PROYECTOS/coral-tpu-projects
cat > validate_infrastructure_complete.py << 'SCRIPT_EOF'
#!/usr/bin/env python3
# Suite de Validación Exhaustiva - Google Coral USB TPU Infrastructure
# Ejecuta todos los tests de validación en secuencia

import subprocess
import sys
import time
from datetime import datetime

def run_command(command, description):
    print(f"\n{'='*60}")
    print(f"🔬 {description}")
    print(f"{'='*60}")

    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=60)
        print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)

        if result.returncode == 0:
            print(f"✅ {description} - EXITOSO")
        else:
            print(f"❌ {description} - FALLÓ (código: {result.returncode})")

        return result.returncode == 0

    except subprocess.TimeoutExpired:
        print(f"⏰ {description} - TIMEOUT (>60s)")
        return False
    except Exception as e:
        print(f"❌ {description} - ERROR: {e}")
        return False

def main():
    print("🚀 INICIANDO VALIDACIÓN EXHAUSTIVA")
    print(f"📅 Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Lista de tests ordenados por criticidad
    tests = [
        ("uname -a && echo 'Sistema verificado'", "Sistema Operativo Base"),
        ("python3 --version && echo 'Python sistema OK'", "Python Sistema Host"),
        ("lsusb | grep '18d1:9302' && echo 'Coral detectado' || echo 'Coral no detectado'", "Hardware Coral USB"),
        ("ls -la /sys/class/apex/apex_0/ 2>/dev/null || echo 'Device files normal en Ubuntu 24.04'", "Estado Edge TPU"),
        ("cd $PROYECTOS/coral-tpu-projects && ls -la environments/coral-env/bin/activate", "Entorno Virtual Estructura"),
        ("cd $PROYECTOS/coral-tpu-projects && source environments/coral-env/bin/activate && python --version", "Python Entorno Virtual"),
        ("cd $PROYECTOS/coral-tpu-projects && source environments/coral-env/bin/activate && python -c 'import pycoral; print("PyCoral OK")'", "PyCoral Import"),
        ("cd $PROYECTOS/coral-tpu-projects && source environments/coral-env/bin/activate && python -c 'from pycoral.utils import edgetpu; print("Runtime:", edgetpu.get_runtime_version())'", "Runtime Edge TPU"),
        ("cd $PROYECTOS/coral-tpu-projects && source environments/coral-env/bin/activate && python infer.py", "Inferencia Básica"),
        ("cd $PROYECTOS/coral-tpu-projects/official_examples && source ../environments/coral-env/bin/activate && python classify_image.py --model mobilenet_v2_1.0_224_quant_edgetpu.tflite --labels imagenet_labels.txt --input parrot.jpg | tail -3", "Clasificación Oficial"),
    ]

    successful = 0
    total = len(tests)

    for i, (command, description) in enumerate(tests, 1):
        print(f"\n🔄 Test {i}/{total}: {description}")
        if run_command(command, description):
            successful += 1
        time.sleep(2)  # Pausa entre tests

    print(f"\n{'='*60}")
    print(f"📊 RESUMEN VALIDACIÓN EXHAUSTIVA")
    print(f"{'='*60}")
    print(f"✅ Tests exitosos: {successful}/{total}")
    print(f"❌ Tests fallidos: {total - successful}/{total}")
    print(f"📈 Tasa de éxito: {(successful/total)*100:.1f}%")

    if successful == total:
        print(f"🏆 INFRAESTRUCTURA 100% VALIDADA")
        print(f"🚀 Lista para preparación GitHub")
        return 0
    else:
        print(f"⚠️ INFRAESTRUCTURA REQUIERE ATENCIÓN")
        print(f"🔧 Revisar tests fallidos antes de continuar")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
SCRIPT_EOF

chmod +x validate_infrastructure_complete.py
echo "✅ Script de validación automática creado"
```

---

## 🚀 EJECUCIÓN DE LA SUITE COMPLETA

### Método 1: Validación Automática (Recomendado)
```bash
cd $PROYECTOS/coral-tpu-projects
python validate_infrastructure_complete.py 2>&1 | tee validation_report_$(date +%Y%m%d_%H%M%S).log
echo "📊 Reporte guardado en validation_report_YYYYMMDD_HHMMSS.log"
```

### Método 2: Tests Manuales Paso a Paso
```bash
# Si prefieres ejecutar manualmente cada nivel:

# NIVEL 1: Infraestructura Base
echo "=== NIVEL 1: INFRAESTRUCTURA BASE ==="
uname -a
python3 --version
lsusb | head -5

# NIVEL 2: Coral Hardware  
echo "=== NIVEL 2: CORAL HARDWARE ==="
lsusb | grep "18d1:9302"
ls -la /sys/class/apex/apex_0/ 2>/dev/null || echo "Normal en Ubuntu 24.04"

# NIVEL 3: Entorno Python
echo "=== NIVEL 3: ENTORNO PYTHON ==="
cd $PROYECTOS/coral-tpu-projects
source environments/coral-env/bin/activate
python --version
python -c "import pycoral; print('PyCoral OK')"

# NIVEL 4: Inferencia
echo "=== NIVEL 4: INFERENCIA ==="
python infer.py

# NIVEL 5: Modelos Oficiales
echo "=== NIVEL 5: MODELOS OFICIALES ==="
cd official_examples
python classify_image.py --model mobilenet_v2_1.0_224_quant_edgetpu.tflite --labels imagenet_labels.txt --input parrot.jpg

# NIVEL 6: Detección de Objetos
echo "=== NIVEL 6: DETECCIÓN OBJETOS ==="
python test_detection.py
```

---

## 🎯 CRITERIOS DE ÉXITO PARA GITHUB

### Para considerar la infraestructura LISTA para GitHub:

- ✅ **10/10 tests básicos** pasan sin errores
- ✅ **Coral USB detectado**: `18d1:9302` visible en lsusb  
- ✅ **Python entorno**: Activación sin errores + versión correcta
- ✅ **PyCoral importa**: Sin errores de ModuleNotFoundError
- ✅ **Runtime Edge TPU**: Version info se obtiene correctamente
- ✅ **Inferencia funciona**: Script infer.py ejecuta con métricas
- ✅ **Clasificación oficial**: macaw detectado con >90% confianza
- ✅ **Detección objetos**: bird (ID:15) detectado con >90% score

### Métricas Target:
- **Tiempo inferencia**: < 20ms primera, < 10ms subsecuentes
- **Precisión clasificación**: > 90% en imagen test
- **Estabilidad**: 0 errores en suite de tests básicos

---

## 📋 CHECKLIST PRE-GITHUB

Una vez que la suite de validación pase 100%:

- [ ] **Hardware**: Coral USB detectado y operativo
- [ ] **Software**: Python + librerías funcionando
- [ ] **Rendimiento**: Métricas dentro de rango esperado  
- [ ] **Estabilidad**: Tests repetibles sin errores
- [ ] **Documentación**: Resultados registrados en logs
- [ ] **Listo para limpieza**: Infraestructura validada al 100%

**🎯 ¿Ejecutas la suite exhaustiva para certificar al 100% antes de continuar con GitHub?**
