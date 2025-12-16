# Este acrchivo es le levantamiento inicial del Hardware donde se ejecutara CORAL y el respectivo software yes una referencia para futuros benchamark

:/mnt/proyectos/coral-tpu-projects$ lscpu
Architecture:             x86_64
  CPU op-mode(s):         32-bit, 64-bit
  Address sizes:          43 bits physical, 48 bits virtual
  Byte Order:             Little Endian
CPU(s):                   8
  On-line CPU(s) list:    0-7
Vendor ID:                AuthenticAMD
  Model name:             AMD Ryzen 7 3750H with Radeon Vega Mobile Gfx
    CPU family:           23
    Model:                24
    Thread(s) per core:   2
    Core(s) per socket:   4
    Socket(s):            1
    Stepping:             1
    Frequency boost:      enabled
    CPU(s) scaling MHz:   50%
    CPU max MHz:          2300.0000
    CPU min MHz:          1400.0000
    BogoMIPS:             4591.39
    Flags:                fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clf
                          lush mmx fxsr sse sse2 ht syscall nx mmxext fxsr_opt pdpe1gb rdtscp lm cons
                          tant_tsc rep_good nopl nonstop_tsc cpuid extd_apicid aperfmperf rapl pni pc
                          lmulqdq monitor ssse3 fma cx16 sse4_1 sse4_2 movbe popcnt aes xsave avx f16
                          c rdrand lahf_lm cmp_legacy extapic cr8_legacy abm sse4a misalignsse 3dnowp
                          refetch osvw skinit wdt tce topoext perfctr_core perfctr_nb bpext perfctr_l
                          lc mwaitx cpb hw_pstate ssbd ibpb vmmcall fsgsbase bmi1 avx2 smep bmi2 rdse
                          ed adx smap clflushopt sha_ni xsaveopt xsavec xgetbv1 clzero xsaveerptr ara
                          t npt lbrv svm_lock nrip_save tsc_scale vmcb_clean flushbyasid decodeassist
                          s pausefilter pfthreshold avic v_vmsave_vmload vgif overflow_recov succor s
                          mca sev sev_es
Caches (sum of all):
  L1d:                    128 KiB (4 instances)
  L1i:                    256 KiB (4 instances)
  L2:                     2 MiB (4 instances)
  L3:                     4 MiB (1 instance)
NUMA:
  NUMA node(s):           1
  NUMA node0 CPU(s):      0-7
Vulnerabilities:
  Gather data sampling:   Not affected
  Ghostwrite:             Not affected
  Itlb multihit:          Not affected
  L1tf:                   Not affected
  Mds:                    Not affected
  Meltdown:               Not affected
  Mmio stale data:        Not affected
  Reg file data sampling: Not affected
  Retbleed:               Mitigation; untrained return thunk; SMT vulnerable
  Spec rstack overflow:   Mitigation; Safe RET
  Spec store bypass:      Mitigation; Speculative Store Bypass disabled via prctl
  Spectre v1:             Mitigation; usercopy/swapgs barriers and __user pointer sanitization
  Spectre v2:             Mitigation; Retpolines; IBPB conditional; STIBP disabled; RSB filling; PBRS
                          B-eIBRS Not affected; BHI Not affected
  Srbds:                  Not affected
  Tsx async abort:        Not affected
:/mnt/proyectos/coral-tpu-projects$
:/mnt/proyectos/coral-tpu-projects$ free -h
               total        used        free      shared  buff/cache   available
Mem:            13Gi       2.8Gi       6.2Gi        52Mi       4.6Gi        10Gi
Swap:           14Gi          0B        14Gi
:/mnt/proyectos/coral-tpu-projects$

# VERSION de USB

AB:/mnt/proyectos/coral-tpu-projects$ lsusb -t |grep usb
    |__ Port 002: Dev 002, If 0, Class=Human Interface Device, Driver=usbhid, 1.5M
    |__ Port 004: Dev 003, If 0, Class=Wireless, Driver=btusb, 12M
    |__ Port 004: Dev 003, If 1, Class=Wireless, Driver=btusb, 12M

Puertos USB de tu equipo
Tu equipo HP Pavilion Gaming Laptop 15-ec0xxx tiene dos tipos de puertos USB:

Un puerto USB 3.1 Gen 1 Tipo-C (este puerto es solo para datos, no para carga ni para video).

Un puerto USB 3.1 Gen 1 Tipo-A.

Un puerto USB 2.0 Tipo-A.

Estos puertos te permiten conectar diversos dispositivos como discos duros externos, pendrives, impresoras, etc


En laptop, HP Pavilion Gaming Laptop 15-ec0xxx, tiene tres puertos USB. La versión de cada uno es:

USB Tipo-C (en el lado derecho): Es un puerto USB 3.1 Gen 1.

USB Tipo-A (en el lado derecho): Es un puerto USB 3.1 Gen 1.

USB Tipo-A (en el lado izquierdo): Es un puerto USB 2.0.

# Mostrar arbol de buses USB y velocidades
lsusb -t | grep -i usb


:/mnt/proyectos$ lsusb -t | grep -i usb
    |__ Port 002: Dev 002, If 0, Class=Human Interface Device, Driver=usbhid, 1.5M
    |__ Port 004: Dev 003, If 0, Class=Wireless, Driver=btusb, 12M
    |__ Port 004: Dev 003, If 1, Class=Wireless, Driver=btusb, 12M

# Comprobar membresía en plugdev



1.4 Configurar Reglas udev para Coral USB Accelerator
Cree el archivo de reglas:

bash
sudo tee /etc/udev/rules.d/99-edgetpu.rules <<EOF
# Google Coral USB Accelerator
SUBSYSTEM=="usb", ATTR{idVendor}=="1a6e", MODE="0666", GROUP="plugdev"
EOF

/mnt/proyectos$ ls -lsa /etc/udev/rules.d/
total 108
 4 drwxr-xr-x 2 root root  4096 Aug  1 17:14 .
 4 drwxr-xr-x 4 root root  4096 Aug  1 16:39 ..
16 -rw-r--r-- 1 root root 14820 Aug  1 17:14 70-snap.firefox.rules
 8 -rw-r--r-- 1 root root  5569 Feb 15  2025 70-snap.firmware-updater.rules
 4 -rw-r--r-- 1 root root  2226 Feb 15  2025 70-snap.snapd-desktop-integration.rules
64 -rw-r--r-- 1 root root 63357 Feb 15  2025 70-snap.snapd.rules
 4 -rw-r--r-- 1 root root  3194 Feb 15  2025 70-snap.snap-store.rules
 4 -rw-r--r-- 1 root root  1638 Apr 26 17:04 70-snap.thunderbird.rules
AB:/mnt/proyectos$

AB:/mnt/proyectos/coral-tpu-projects$ ls -lsa /etc/udev/rules.d/
total 112
 4 drwxr-xr-x 2 root root  4096 Sep  3 21:50 .
 4 drwxr-xr-x 4 root root  4096 Aug  1 16:39 ..
16 -rw-r--r-- 1 root root 14840 Sep  3 21:48 70-snap.firefox.rules
 8 -rw-r--r-- 1 root root  5569 Feb 15  2025 70-snap.firmware-updater.rules
 4 -rw-r--r-- 1 root root  2226 Feb 15  2025 70-snap.snapd-desktop-integration.rules
64 -rw-r--r-- 1 root root 63357 Feb 15  2025 70-snap.snapd.rules
 4 -rw-r--r-- 1 root root  3194 Feb 15  2025 70-snap.snap-store.rules
 4 -rw-r--r-- 1 root root  1638 Apr 26 17:04 70-snap.thunderbird.rules
 4 -rw-r--r-- 1 root root   102 Sep  3 21:50 99-edgetpu.rules
AB:/mnt/proyectos/coral-tpu-projects$
AB:/mnt/proyectos/coral-tpu-projects$ cat /etc/udev/rules.d/99-edgetpu.rules
# Google Coral USB Accelerator
SUBSYSTEM=="usb", ATTR{idVendor}=="1a6e", MODE="0666", GROUP="plugdev"
AB:/mnt/proyectos/coral-tpu-projects$
AB:/mnt/proyectos/coral-tpu-projects$


# Deteccion del Coral USB al conectarlo 
AB:~$ sudo dmesg -w | grep 1a6e
[112249.892468] usb 2-2: New USB device found, idVendor=1a6e, idProduct=089a, bcdDevice= 1.00

AB:~$ sudo dmesg -w | grep 089a
[112249.892468] usb 2-2: New USB device found, idVendor=1a6e, idProduct=089a, bcdDevice= 1.00

$dmseg -w
[112249.879189] usb 2-2: new SuperSpeed USB device number 2 using xhci_hcd
[112249.892468] usb 2-2: New USB device found, idVendor=1a6e, idProduct=089a, bcdDevice= 1.00
[112249.892523] usb 2-2: New USB device strings: Mfr=0, Product=0, SerialNumber=0


AB:/mnt/proyectos/coral-tpu-projects/docs$ lsusb
Bus 001 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
Bus 001 Device 003: ID 0bda:b00c Realtek Semiconductor Corp. Bluetooth Radio
Bus 001 Device 004: ID 1c4f:0034 SiGma Micro XM102K Optical Wheel Mouse
Bus 002 Device 001: ID 1d6b:0003 Linux Foundation 3.0 root hub
Bus 002 Device 002: ID 1a6e:089a Global Unichip Corp.
Bus 003 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
Bus 003 Device 002: ID 0408:5365 Quanta Computer, Inc. HP TrueVision HD Camera
Bus 004 Device 001: ID 1d6b:0003 Linux Foundation 3.0 root hub
AB:/mnt/proyectos/coral-tpu-projects/docs

EL DISPOSITIVO Tiene el siguiente comportamiento : 
Explicación del Comportamiento Normal del Coral USB
Basándose en la información encontrada, el Coral USB Accelerator tiene un comportamiento especial:

Estado Inicial (Sin Inicializar)
Vendor ID: 1a6e (Global Unichip Corp.)

Product ID: 089a

Estado: Dispositivo sin firmware cargado

Estado Operativo (Después de Primera Inferencia)
Vendor ID: 18d1 (Google Inc.)

Product ID: 9302

Estado: Firmware cargado y listo para usar

Verificación Correcta del Dispositivo

Y EFECTIVAMENTE EN LSUSB aparece como:
Bus 002 Device 002: ID 1a6e:089a Global Unichip Corp.


