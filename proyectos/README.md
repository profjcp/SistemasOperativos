# Proyectos Integradores · Sistemas Operativos

Los proyectos integran los conocimientos de múltiples unidades. Todos se implementan en **Python**, ejecutan sobre el SO real y aplican conceptos teóricos vistos en clase.

---

## 📋 Proyecto 1 · Simulador de Sistema Operativo (Unidades 3, 4, 5)

**Valor: 5 puntos (Trabajo Práctico)**  
**Unidades:** Procesos, E/S, Administración de Memoria

### Descripción

Construir un **simulador visual** de un sistema operativo simplificado que integre:
- Planificación de procesos (FCFS, SJF o Round Robin)
- Gestión de memoria con particiones
- Detección de deadlock básico

### Especificación

```python
class SimuladorSO:
    """
    Simula el núcleo de un sistema operativo:
    - Cola de procesos listos
    - Planificador configurable
    - Mapa de memoria en tiempo real
    - Detección de deadlock
    """
    
    def __init__(self, ram_mb: int, algoritmo: str, quantum: int = 4):
        """
        Args:
            ram_mb: Tamaño total de la RAM en MB.
            algoritmo: 'FCFS', 'SJF' o 'RR'.
            quantum: Solo para Round Robin.
        """
        ...
    
    def cargar_proceso(self, pid: str, tamanio_mb: int, rafaga_ms: int) -> bool:
        """Carga un proceso en memoria y lo pone en la cola de listos."""
        ...
    
    def ejecutar_paso(self) -> dict:
        """
        Ejecuta un 'tick' del planificador.
        Retorna el estado actual del sistema.
        """
        ...
    
    def imprimir_estado(self) -> None:
        """Muestra el mapa de memoria y la cola de procesos."""
        ...
    
    def ejecutar_hasta_fin(self) -> dict:
        """Ejecuta hasta que no queden procesos. Retorna métricas."""
        ...
```

### Interfaz esperada (ejecución del simulador)

```
╔═══════════════════════════════════════════════════════╗
║         SIMULADOR DE SISTEMA OPERATIVO                ║
║         Algoritmo: Round Robin | Quantum: 4ms         ║
╠═══════════════════════════════════════════════════════╣
║  TIEMPO: 12 ms                                        ║
║                                                       ║
║  CPU: [P2] ████████████░░░░░░ 60%                     ║
║                                                       ║
║  MEMORIA (512 MB):                                    ║
║  [SO:64MB][P1:100MB][P2:80MB][LIBRE:268MB]            ║
║                                                       ║
║  COLA LISTOS: P3(rafaga=15) → P4(rafaga=8)            ║
║                                                       ║
║  Completados: P5(retorno=8ms), P6(retorno=20ms)       ║
╚═══════════════════════════════════════════════════════╝
```

### Criterios de evaluación

| Criterio | Puntos |
|----------|--------|
| Planificador funciona correctamente | 30 |
| Gestión de memoria implementada | 25 |
| Visualización del estado del sistema | 20 |
| Métricas al finalizar (t. promedio espera, retorno) | 15 |
| Código limpio con docstrings | 10 |
| **Total** | **100** |

---

## 📋 Proyecto 2 · Sistema de Archivos con Seguridad (Unidades 6, 8)

**Valor: 5 puntos (Trabajo Práctico)**  
**Unidades:** Sistema de Archivos, Seguridad

### Descripción

Implementar un **sistema de archivos virtual** con control de acceso por usuarios y roles. Los datos se persisten en disco (JSON).

### Especificación

```python
class SistemaArchivosSeguro:
    """
    Sistema de archivos con:
    - Árbol de directorios virtual
    - Usuarios con contraseñas (hash+salt)
    - Permisos por archivo (lectura, escritura, ejecución)
    - Log de auditoría
    - Persistencia en JSON
    """
    
    def iniciar_sesion(self, usuario: str, contrasena: str) -> bool: ...
    def cerrar_sesion(self) -> None: ...
    
    def crear_directorio(self, ruta: str) -> bool: ...
    def crear_archivo(self, ruta: str, contenido: str) -> bool: ...
    def leer_archivo(self, ruta: str) -> Optional[str]: ...
    def eliminar(self, ruta: str) -> bool: ...
    def listar(self, ruta: str = "/") -> list: ...
    
    def cambiar_permisos(self, ruta: str, permisos: str) -> bool: ...
    def cambiar_propietario(self, ruta: str, usuario: str) -> bool: ...
    
    def ver_log(self) -> list: ...
    def guardar(self, archivo: str) -> None: ...
    def cargar(self, archivo: str) -> None: ...
```

### Funcionalidades requeridas

- Login/logout de usuarios (contraseñas con hash)
- Árbol de directorios con rutas absolutas
- Permisos tipo Unix: `rwxrwxrwx` (propietario, grupo, otros)
- Verificar permisos antes de cada operación
- Log completo de todas las operaciones
- Persistencia en JSON (guardar y cargar el sistema completo)

### Ejemplo de uso esperado

```
> login admin password123
✓ Sesión iniciada como 'admin'

> mkdir /documentos
✓ /documentos creado

> crear /documentos/tarea.txt "Contenido de la tarea"
✓ Archivo creado (propietario: admin, permisos: rw-r--r--)

> login alumno pass456
✓ Sesión iniciada como 'alumno'

> leer /documentos/tarea.txt
✓ "Contenido de la tarea"   (tiene permiso de lectura)

> eliminar /documentos/tarea.txt
✗ Denegado: 'alumno' no tiene permiso de escritura
```

---

## 📋 Proyecto 3 · Monitor del Sistema (Unidades 1, 2, 3, 4, 5)

**Valor: 5 puntos (Trabajo de Investigación)**  
**Unidades:** Todas

### Descripción

Construir un **monitor de sistema en tiempo real** que muestre en consola las estadísticas del SO real donde se ejecuta.

### Librerías Python permitidas

```python
import os          # información del sistema
import platform    # SO, arquitectura
import subprocess  # ejecutar comandos del SO
import shutil      # espacio en disco
import time        # temporizador
import datetime    # fecha y hora
```

### Pantalla esperada (se actualiza cada 2 segundos)

```
╔══════════════════════════════════════════════════════════╗
║     🖥️  MONITOR DEL SISTEMA — 15:42:30                  ║
╠══════════════════════════════════════════════════════════╣
║  SO: Windows 10 | Equipo: PC-LABORATORIO | Arch: x86_64 ║
╠══════════════════════════════════════════════════════════╣
║  DISCO:                                                  ║
║    C:\  Total: 500 GB | Usado: 320 GB | Libre: 180 GB   ║
║    [████████████████████░░░░░░░░░░] 64%                 ║
╠══════════════════════════════════════════════════════════╣
║  DIRECTORIO ACTUAL: C:\Usuarios\Juan\Documentos          ║
║  Archivos: 42 | Subdirectorios: 8                        ║
╠══════════════════════════════════════════════════════════╣
║  VARIABLES DE ENTORNO (primeras 5):                      ║
║    PATH = C:\Windows\System32;C:\Python...               ║
║    USERNAME = Juan                                       ║
╠══════════════════════════════════════════════════════════╣
║  [R] Refrescar  [Q] Salir                                ║
╚══════════════════════════════════════════════════════════╝
```

### Entregables

```
proyecto3_monitor/
├── README.md          ← instrucciones de uso
├── monitor.py         ← código principal
└── informe.pdf        ← reporte de 2 páginas explicando:
                          - qué información muestra y por qué
                          - qué llamadas al SO hace Python
                          - relación con las unidades del curso
```

---

## 📁 Estructura de Entrega

Cada proyecto se entrega en una carpeta:

```
proyectoN_apellido_nombre/
├── README.md          ← cómo ejecutar el proyecto
├── main.py            ← punto de entrada
├── *.py               ← otros módulos si necesario
└── datos/             ← archivos de datos de prueba (si aplica)
```

### Cómo ejecutar

```bash
python main.py          # ejecución normal
python main.py --demo   # demostración automática sin interacción
```
