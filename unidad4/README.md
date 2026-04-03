# Unidad 4 · Entrada / Salida (E/S)

## 🎯 Objetivo

Comprender los principios del hardware y software de E/S, los tipos de dispositivos, controladores, y el problema del bloqueo mutuo (deadlock).

---

## 4.1 Principios del Hardware de E/S

Los dispositivos de E/S se comunican con la CPU a través de **buses** y **controladores**.

```
┌───────────────────────────────────────────────────────────┐
│                         CPU                               │
└───────────────────────────┬───────────────────────────────┘
                            │ Bus del sistema
       ┌────────────────────┼────────────────────┐
       ↓                    ↓                    ↓
┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐
│ Controlador  │  │ Controlador  │  │    Controlador        │
│   de disco   │  │   de video   │  │    de teclado/ratón   │
└──────┬───────┘  └──────┬───────┘  └──────────┬───────────┘
       │                  │                     │
   💾 Disco          🖥️ Monitor           ⌨️🖱️ Teclado/Ratón
```

### Técnicas de E/S

| Técnica | Descripción | Uso |
|---------|-------------|-----|
| **E/S programada** | La CPU espera activamente hasta que E/S termina (polling) | Dispositivos simples |
| **E/S por interrupciones** | El dispositivo interrumpe a la CPU cuando termina | La mayoría de dispositivos |
| **DMA (Direct Memory Access)** | El dispositivo transfiere datos directamente a RAM sin CPU | Disco, tarjeta de red |

### E/S por Interrupciones (más eficiente)

```
CPU                           Dispositivo E/S
 │                                 │
 │──── Solicitar E/S ─────────────▶│
 │                                 │ (haciendo E/S)
 │◀═══ Continúa con otros trabajos │
 │                                 │
 │◀─── INTERRUPCIÓN ───────────────│ (E/S completada)
 │  Maneja la interrupción         │
 │  Retoma trabajo anterior        │
```

---

## 4.2 Dispositivos de E/S

### Clasificación por velocidad

```
Velocidad de transferencia:
  Teclado        1-100 bytes/s    ███
  Mouse          100-200 bytes/s  ████
  Impresora      10 KB/s          ██████
  USB 2.0        60 MB/s          ████████████
  Disco SATA     600 MB/s         ████████████████████
  RAM DDR4       50 GB/s          ████████████████████████████████
```

### Clasificación por modo de acceso

| Tipo | Característica | Ejemplo |
|------|---------------|---------|
| **Bloque** | Transferencia en bloques de tamaño fijo | Disco duro, SSD, USB |
| **Carácter** | Transferencia byte a byte | Teclado, mouse, impresora |
| **Red** | Paquetes, sin posición fija | Tarjeta de red |

---

## 4.3 Controladores de Dispositivos

Un **controlador (driver)** es el software que hace de intermediario entre el SO y el hardware.

```
Aplicación                  (solicita leer un archivo)
    ↓
Sistema Operativo           (gestiona el sistema de archivos)
    ↓
Driver / Controlador        (traduce al lenguaje del hardware)
    ↓
Hardware (disco)            (realiza la operación física)
```

### Capas del software de E/S

```
┌───────────────────────────────────┐
│     Manejadores de interrupciones │  ← nivel más bajo del SO
├───────────────────────────────────┤
│     Controladores de dispositivo  │  ← drivers
├───────────────────────────────────┤
│   Software de E/S independiente   │  ← caché, spool, buffering
│         del dispositivo           │
├───────────────────────────────────┤
│       Software de E/S de         │  ← llamadas del sistema
│           usuario                 │
└───────────────────────────────────┘
```

---

## 4.4 Principios del Software de E/S

### Buffering

El SO usa **buffers** (zonas de memoria temporal) para mejorar el rendimiento:

```
Sin buffer:
  App ──────────────────────────────────▶ Disco
       (espera por cada byte)

Con buffer:
  App ──▶ Buffer(RAM) ──── (cuando se llena) ──▶ Disco
       (continúa trabajando)     (escritura en bloque)
```

### Spooling

Sistema de cola para dispositivos lentos (como impresoras):

```
Trabajo 1 ──▶ ┌──────────┐
Trabajo 2 ──▶ │  SPOOL   │ ──▶ Impresora
Trabajo 3 ──▶ │  (cola)  │       (un trabajo a la vez)
              └──────────┘
```

---

## 4.5 Bloqueo Mutuo (Deadlock)

Un **deadlock** ocurre cuando dos o más procesos se bloquean mutuamente esperando recursos que el otro tiene.

### Ejemplo clásico: cruce de autos

```
        ↓ Auto A quiere ir al Norte
═══════╗     ╔═══════
       ║  ↗  ║
→ Auto ║     ║ ← Auto
   B   ║     ║    D
       ║  ↙  ║
═══════╝     ╚═══════
        ↑ Auto C quiere ir al Sur

¡Ninguno puede avanzar! = DEADLOCK
```

### Ejemplo en sistemas operativos

```
Proceso P1 tiene: Recurso A
Proceso P2 tiene: Recurso B

P1 solicita: Recurso B → BLOQUEADO (P2 lo tiene)
P2 solicita: Recurso A → BLOQUEADO (P1 lo tiene)

Estado: DEADLOCK — nadie puede continuar
```

### Condiciones de Coffman (las 4 deben cumplirse para deadlock)

| Condición | Descripción |
|-----------|-------------|
| **Exclusión mutua** | Un recurso solo puede ser usado por un proceso a la vez |
| **Retención y espera** | Un proceso retiene recursos mientras espera otros |
| **No preempción** | Los recursos no se pueden quitar a la fuerza |
| **Espera circular** | Cadena circular de procesos esperándose mutuamente |

### Estrategias para manejar deadlocks

| Estrategia | Descripción |
|-----------|-------------|
| **Prevención** | Eliminar alguna condición de Coffman |
| **Evasión** | Algoritmo del Banquero (solo asigna si el estado es seguro) |
| **Detección y recuperación** | Permitir el deadlock, detectarlo y eliminar procesos |
| **Ignorar** | Algunos SO simplemente ignoran el deadlock (Windows, Linux) |

---

## Ejercicios sugeridos

1. Describir las cuatro condiciones necesarias para deadlock con un ejemplo propio.
2. Ejecutar el simulador de deadlock y documentar un caso donde se detecte interbloqueo.
3. Aplicar el algoritmo del banquero a un conjunto de procesos y determinar si el estado es seguro.

## Rubrica de la unidad

| Criterio | 5 | 3 | 1 |
|----------|---|---|---|
| Comprension conceptual | Explica E/S, polling, interrupciones y deadlock con precision | Explica parcialmente | Confusiones importantes |
| Implementacion / evidencia | Simulacion funcional y casos documentados | Simulacion parcial | No ejecuta correctamente |
| Analisis de resultados | Evalua estrategias de prevencion y justifica eleccion | Describe sin profundizar | Sin analisis |
| Calidad tecnica | Codigo limpio, salida clara y pruebas completas | Codigo funcional | Codigo poco funcional o desordenado |

## Mini-proyecto

Simular un escenario de asignacion de recursos con al menos 4 procesos y 3 tipos de recurso donde:

1. Se demuestre la existencia de un deadlock
2. Se aplique una estrategia de prevencion o deteccion
3. Se documente el antes y despues con evidencia de ejecucion

---

## Archivos de esta unidad

| Archivo | Descripcion |
|---------|-------------|
| [`practica/02_deadlock.py`](./practica/02_deadlock.py) | Detectar y visualizar deadlocks |
