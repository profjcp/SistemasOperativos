# Unidad 2 · Introducción a los Sistemas Operativos

## 🎯 Objetivo

Comprender qué es un sistema operativo, su historia y evolución, y los conceptos fundamentales que lo componen.

---

## 2.1 Definición de Sistemas Operativos

Un **Sistema Operativo (SO)** es el software fundamental que actúa como intermediario entre el hardware de la computadora y los programas del usuario.

```
┌──────────────────────────────────────────┐
│            USUARIO                       │
├──────────────────────────────────────────┤
│     Aplicaciones (Word, Chrome, etc.)    │
├──────────────────────────────────────────┤
│   ┌──────────────────────────────────┐   │
│   │      SISTEMA OPERATIVO           │   │
│   │  (Kernel + Servicios + Shell)    │   │
│   └──────────────────────────────────┘   │
├──────────────────────────────────────────┤
│     Hardware (CPU, RAM, Disco, etc.)     │
└──────────────────────────────────────────┘
```

### Funciones principales del SO

| Función | Descripción |
|---------|-------------|
| **Gestión de procesos** | Crear, pausar, terminar programas |
| **Gestión de memoria** | Asignar/liberar RAM a cada programa |
| **Gestión de archivos** | Organizar datos en disco |
| **Gestión de E/S** | Controlar teclado, pantalla, disco, red |
| **Seguridad** | Controlar acceso de usuarios |
| **Interfaz de usuario** | Shell o interfaz gráfica |

---

## 2.2 Evolución de los Sistemas Operativos

```
1940s        → Máquinas sin SO (programación directa en hardware)
1955-1965    → 1ª generación: transistores, sistemas por lotes
1965-1980    → 2ª/3ª generación: circuitos integrados, multiprogramación
1980-1990    → 4ª generación: PCs, MS-DOS, primeras GUI
1990-2000    → Windows 3.1, 95, 98 / Linux / MacOS
2000-hoy     → Windows 7/10/11, Linux moderno, Android, iOS
```

---

## 2.3 Primera Generación (1955–1965): Transistores y Sistemas por Lote

### Sistemas por lote (Batch Systems)

Los trabajos se agrupaban en "lotes" y se procesaban sin interacción del usuario.

```
Proceso por lotes:
┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐
│Trabajo 1│ →  │Trabajo 2│ →  │Trabajo 3│ →  │Trabajo 4│
│  (JOB)  │    │  (JOB)  │    │  (JOB)  │    │  (JOB)  │
└─────────┘    └─────────┘    └─────────┘    └─────────┘
   ↑                                              ↓
Se cargaban en tarjetas perforadas            Resultado impreso

Problema: si falla el trabajo 2, los siguientes esperan.
CPU a menudo inactiva mientras se carga el siguiente trabajo.
```

### Características

- Sin interacción con el usuario durante la ejecución
- Operadores físicamente cargaban tarjetas perforadas
- Un programa a la vez (monoprogramación)
- Ineficiencia: CPU esperaba operaciones de E/S

---

## 2.4 Tercera Generación (1965–1980): Circuitos Integrados y Multiprogramación

### Multiprogramación

La solución al problema de la CPU ociosa: mientras un programa espera E/S, **otro programa usa la CPU**.

```
SIN multiprogramación:
  Proceso A: ████████░░░░░░░░░░░░████████░░░░░░░░ (░ = esperando E/S)
  CPU:        ████████            ████████           (mucho tiempo libre)

CON multiprogramación:
  Proceso A: ████████░░░░░░░░░░░░████████░░░░░░░░
  Proceso B:         ████████            ████████
  CPU:        ████████████████████████████████████ (uso casi al 100%)
```

### Tiempo Compartido (Time Sharing)

Evolución de la multiprogramación: cada usuario recibe "un turno" de CPU periódicamente, creando la ilusión de uso exclusivo.

```
  Usuario 1:  ─── [turno] ─────────── [turno] ──────────
  Usuario 2:  ──────────── [turno] ─────────── [turno] ──
  Usuario 3:  ─ [turno] ──────────── [turno] ────────────
              → Tiempo
```

---

## 2.5 Cuarta Generación (1980–1990): Computadoras Personales

### Hitos importantes

```
1981 → IBM PC con MS-DOS (interfaz de línea de comandos)
1984 → Apple Macintosh (primera GUI popular)
1985 → Windows 1.0 (GUI sobre MS-DOS)
1991 → Linux (kernel de código abierto por Linus Torvalds)
1995 → Windows 95 (SO autónomo con GUI)
2021 → Windows 11 (seguridad reforzada, TPM y virtualización integrada)
```

### Comparativa de interfaces

```
MS-DOS (CLI):                    Windows 11 (GUI):
C:\> dir                         ┌────────────────────┐
C:\> cd documentos               │  🖥️  📁  🌐  📧    │
C:\DOCUMENTOS> copy a.txt b.txt  │                    │
C:\DOCUMENTOS> _                 │   [Iconos y menús] │
                                 └────────────────────┘
```

---

## 2.6 Conceptos de Sistemas Operativos

### 2.6.1 Procesos

Un **proceso** es un programa en ejecución. Incluye el código, datos, y recursos asignados por el SO.

```
Programa (pasivo)  +  CPU + RAM + Recursos  =  Proceso (activo)
  archivo .exe          asignados por el SO
```

**Estados de un proceso:**
```
             ┌──── Nuevo ────┐
             ↓               │
           Listo ──→ Ejecutando ──→ Terminado
             ↑       ↓
             └── Bloqueado
                 (esperando E/S)
```

### 2.6.2 Archivos

Un **archivo** es una colección de datos almacenados en disco con un nombre.

```
Tipos de archivos:
  📄 Texto:     .txt, .csv, .py, .html
  🖼️ Imagen:   .jpg, .png, .bmp, .gif
  🎵 Audio:     .mp3, .wav, .ogg
  📹 Video:     .mp4, .avi, .mkv
  ⚙️ Ejecutable: .exe (Windows), sin extensión (Linux)
  📦 Comprimido: .zip, .rar, .tar.gz
```

### 2.6.3 Comandos y Shell

La **Shell** es el intérprete de comandos, la interfaz textual entre el usuario y el kernel.

```
              Shell (intérprete)
Usuario ──→  bash / cmd.exe / PowerShell  ──→  Kernel del SO
 (escribe)          (interpreta)               (ejecuta)
```

---

## 2.7 Tipos de Sistemas Operativos

| Tipo | Descripción | Ejemplo |
|------|-------------|---------|
| **Monotarea** | Un proceso a la vez | MS-DOS |
| **Multitarea** | Múltiples procesos concurrentes | Windows, Linux |
| **Multiusuario** | Múltiples usuarios simultáneos | Unix, Linux server |
| **Tiempo real** | Respuesta garantizada en tiempo | QNX, VxWorks |
| **Distribuido** | Nodos de red cooperan como uno | Hadoop, Kubernetes |
| **Embebido** | Para dispositivos específicos | Android, FreeRTOS |

---

## Ejercicios sugeridos

1. Construir una linea de tiempo con los hitos mas importantes de cada generacion de SO.
2. Comparar tres tipos de SO (monotarea, multitarea y distribuido) indicando ejemplos reales.
3. Clasificar cinco SO actuales segun su tipo y justificar la clasificacion.

## Rubrica de la unidad

| Criterio | 5 | 3 | 1 |
|----------|---|---|---|
| Comprension conceptual | Explica generaciones y tipos con precision | Explica parcialmente | Confusiones importantes |
| Implementacion / evidencia | Comparativa completa y bien fundamentada | Comparativa parcial | Sin evidencia verificable |
| Analisis de resultados | Relaciona la evolucion con problemas que resolvio cada generacion | Describe sin profundizar | Sin analisis |
| Calidad tecnica | Presentacion clara, ordenada y con fuentes | Presentacion aceptable | Desorganizada o sin fuentes |

## Mini-proyecto

Elaborar un informe comparativo de al menos 3 SO actuales (Windows 11, una distribucion Linux y macOS) indicando:

1. Tipo de SO y arquitectura del kernel
2. Modelo de procesos y planificacion
3. Sistema de archivos principal
4. Herramientas de seguridad integradas

---

## Archivos de esta unidad

| Archivo | Descripcion |
|---------|-------------|
| [`README.md`](./README.md) | Fundamentos teoricos, evolucion y clasificacion de sistemas operativos |
