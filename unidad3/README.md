# Unidad 3 · Procesos y Planificación

## 🎯 Objetivo

Comprender el modelo de proceso y aplicar los algoritmos de planificación FCFS, SJF y Round Robin, analizando sus ventajas y desventajas.

---

## 3.1 Introducción a los Procesos

### ¿Qué es un proceso?

Un **proceso** es la unidad de ejecución básica en un sistema operativo. Es un programa en ejecución con su propio espacio de memoria, registros y recursos.

```
Componentes de un proceso:
┌─────────────────────────────┐
│  Código (instrucciones)     │  ← texto del programa
├─────────────────────────────┤
│  Datos                      │  ← variables globales
├─────────────────────────────┤
│  Heap (memoria dinámica)    │  ← malloc, new, listas
├─────────────────────────────┤
│  Pila (Stack)               │  ← variables locales, retornos
└─────────────────────────────┘
+ PCB (Process Control Block): metadata del proceso
```

### Process Control Block (PCB)

El SO mantiene un **PCB** por cada proceso con toda su información:

```python
# Estructura del PCB (simplificada)
class PCB:
    pid: int          # identificador único del proceso
    estado: str       # nuevo, listo, ejecutando, bloqueado, terminado
    programa_counter: int  # próxima instrucción a ejecutar
    registros: dict   # estado de los registros de la CPU
    prioridad: int    # prioridad de planificación
    memoria_base: int # dirección base en memoria
    tiempo_llegada: int
    tiempo_rafaga: int  # tiempo de CPU que necesita
```

### Estados de un proceso

```
    ┌─────────────────────────────────────────────────────┐
    │                                                     │
    ▼                                                     │
[NUEVO] ──crear──▶ [LISTO] ──planificador──▶ [EJECUTANDO] ──terminar──▶ [TERMINADO]
                      ▲                           │
                      │      ◀──preempción────────┘
                      │                           │
                      └──I/O completa─── [BLOQUEADO] ◀──I/O o evento──┘
```

---

## 3.1.1 El Modelo del Proceso

### Multiprogramación y la ilusión del paralelismo

```
Realidad (1 CPU):          Lo que el usuario percibe:
  P1: ██░░██░░████         P1: ██████████████████████
  P2: ░░██░░██░░░░         P2: ██████████████████████
      → tiempo                 → tiempo (simultáneo)

El SO alterna tan rápido entre procesos que parecen
ejecutarse en paralelo.
```

---

## 3.2 Planificación de Procesos

El **planificador (scheduler)** decide qué proceso recibe la CPU en cada momento.

### Criterios de evaluación

| Criterio | Objetivo |
|----------|----------|
| **Utilización de CPU** | Maximizar el uso de la CPU |
| **Throughput** | Maximizar procesos completados por unidad de tiempo |
| **Tiempo de retorno** | Minimizar tiempo desde llegada hasta finalización |
| **Tiempo de espera** | Minimizar tiempo que un proceso espera en la cola |
| **Tiempo de respuesta** | Minimizar tiempo hasta primera respuesta |

---

## 3.2.1 FCFS — First Come First Served (Primero en Llegar, Primero en Ser Atendido)

**Política:** Los procesos se atienden en el orden en que llegan.

```
Ejemplo: Procesos con sus tiempos de ráfaga (burst time)

Proceso  Llegada  Ráfaga
  P1       0       24
  P2       1        3
  P3       2        3

Diagrama de Gantt:
|   P1 (24)   |P2(3)|P3(3)|
0            24   27   30

Tiempos de espera:
  P1: 0     (no esperó)
  P2: 24-1 = 23
  P3: 27-2 = 25
  Promedio: (0 + 23 + 25) / 3 = 16 ms

Problema: "Efecto convoy" → procesos cortos esperan mucho
          si hay uno largo al frente.
```

---

## 3.2.2 SJF — Shortest Job First (El Trabajo Más Corto Primero)

**Política:** Se atiende primero el proceso con menor tiempo de ráfaga.

```
Mismo ejemplo con SJF:

Proceso  Llegada  Ráfaga
  P1       0       24    ← se ejecuta primero (llegó antes)
  P2       1        3    ← segundo (más corto de los listos)
  P3       2        3    ← tercero

|   P1 (24)   |P2|P3|   ← igual que FCFS aquí, pero:

Si todos llegaran al tiempo 0:
  Orden: P2(3), P3(3), P1(24)

|P2|P3|    P1 (24)    |
 0  3  6             30

Tiempos de espera:
  P2: 0
  P3: 3
  P1: 6
  Promedio: (0 + 3 + 6) / 3 = 3 ms  ← mucho mejor que FCFS

Ventaja: mínimo tiempo promedio de espera
Desventaja: puede haber "inanición" (starvation) de procesos largos
```

---

## 3.2.3 Round Robin (RR) — Planificación Circular

**Política:** Cada proceso recibe un "quantum" de tiempo fijo. Si no termina, va al final de la cola.

```
Quantum = 4 ms

Proceso  Llegada  Ráfaga
  P1       0       24
  P2       0        3
  P3       0        3

Diagrama de Gantt (quantum=4):
|P1 |P2 |P3 |P1 |P1 |P1 |P1 |P1 |
 0   4   7  10  14  18  22  26  30
     ↑   ↑   ↑
    P2  P3  P1 continúa (tenía 20 ms restantes → 5 turnos más)

Tiempos de espera:
  P1: (10-4) + (14-10) + (18-14) + (22-18) + (26-22) = 18  → espera: 18-24 = ... calculado como retorno-ráfaga
  P2: 4-3 = 4
  P3: 7-3 = 4

Ventaja: equitativo, buena respuesta para procesos interactivos
Desventaja: mucho cambio de contexto si quantum es muy pequeño
```

---

## Ejercicios sugeridos

1. Calcular a mano los tiempos de espera y retorno para un lote de 5 procesos con FCFS, SJF y Round Robin.
2. Ejecutar el simulador de planificacion y comparar graficamente los resultados de los tres algoritmos.
3. Proponer un escenario donde Round Robin sea claramente mejor que SJF y justificar.

## Rubrica de la unidad

| Criterio | 5 | 3 | 1 |
|----------|---|---|---|
| Comprension conceptual | Explica estados, transiciones y algoritmos con precision | Explica parcialmente | Confusiones importantes |
| Implementacion / evidencia | Simulacion correcta con resultados verificables | Simulacion parcial | No ejecuta o resultados incorrectos |
| Analisis de resultados | Compara algoritmos, identifica ventajas y limitaciones | Describe sin profundizar | Sin analisis |
| Calidad tecnica | Codigo claro, salida legible y bien documentada | Codigo funcional | Codigo poco funcional o desordenado |

## Mini-proyecto

Disenar un experimento donde se comparen al menos 3 algoritmos de planificacion con distintos conjuntos de procesos y se presente:

1. Tabla de resultados (tiempo de espera, retorno, throughput)
2. Grafico comparativo
3. Conclusion sobre cual algoritmo conviene segun la carga

---

## Archivos de esta unidad

| Archivo | Descripcion |
|---------|-------------|
| [`practica/01_simulador_planificacion.py`](./practica/01_simulador_planificacion.py) | Simulador FCFS, SJF y Round Robin |
