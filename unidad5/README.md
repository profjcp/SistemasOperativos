# Unidad 5 · Administración de Memoria

## 🎯 Objetivo

Comprender cómo el sistema operativo administra la memoria RAM: desde la monoprogramación hasta la memoria virtual con paginación.

---

## 5.1 Administración Básica de la Memoria

La memoria RAM debe repartirse entre el SO y todos los procesos activos.

```
Mapa de memoria típico:
┌─────────────────────┐ ← dirección alta (ej: 4 GB)
│  Sistema Operativo  │  siempre residente en memoria
├─────────────────────┤
│    Proceso A        │
├─────────────────────┤
│    Proceso B        │
├─────────────────────┤
│    Proceso C        │
├─────────────────────┤
│   (memoria libre)   │
└─────────────────────┘ ← dirección 0
```

---

## 5.1.1 Monoprogramación sin Intercambio ni Paginación

El sistema más simple: **un solo proceso en memoria a la vez**.

```
┌─────────────────────┐
│  Sistema Operativo  │
├─────────────────────┤
│                     │
│   UN SOLO PROCESO   │
│                     │
└─────────────────────┘

Ventaja: Muy simple de implementar.
Desventaja: CPU ociosa mientras el proceso espera E/S.
Ejemplo historico: sistemas monotarea de primera generacion de PC.
```

---

## 5.1.2 Multiprogramación con Particiones Fijas

La memoria se divide en **particiones de tamaño fijo** y cada proceso ocupa una.

```
Memoria con 4 particiones fijas:
┌─────────────────────┐
│  Sistema Operativo  │
├─────────────────────┤ ← 256 MB
│   Partición 1       │ 64 MB  → Proceso A (50 MB) + 14 MB PERDIDOS
├─────────────────────┤ ← 320 MB
│   Partición 2       │ 128 MB → Proceso B (30 MB) + 98 MB PERDIDOS
├─────────────────────┤ ← 448 MB
│   Partición 3       │ 64 MB  → vacía
├─────────────────────┤ ← 512 MB
│   Partición 4       │ 256 MB → Proceso C (200 MB) + 56 MB PERDIDOS
└─────────────────────┘

Problema: FRAGMENTACIÓN INTERNA (espacio desperdiciado dentro de particiones)
```

---

## 5.1.3 Multiprogramación con Particiones Variables

Las particiones se crean dinámicamente según el tamaño de cada proceso.

```
Antes:
┌────────────────────────┐
│  SO                    │
├────────────────────────┤
│  Proceso A (50 MB)     │
├────────────────────────┤
│  Proceso B (30 MB)     │
├────────────────────────┤
│  Proceso C (200 MB)    │
├────────────────────────┤
│  LIBRE (220 MB)        │
└────────────────────────┘

Después de terminar B:
┌────────────────────────┐
│  SO                    │
├────────────────────────┤
│  Proceso A (50 MB)     │
├────────────────────────┤
│  LIBRE (30 MB)         │  ← Fragmentación externa
├────────────────────────┤
│  Proceso C (200 MB)    │
├────────────────────────┤
│  LIBRE (220 MB)        │
└────────────────────────┘
```

---

## 5.2 Intercambio (Swapping)

Cuando la RAM se llena, el SO mueve un proceso completo a disco y trae otro.

```
RAM                    DISCO (área de swap)
┌──────────────┐       ┌──────────────────┐
│ SO           │       │                  │
├──────────────┤  ←──  │  Proceso D       │ swap-in
│ Proceso A    │       │  (en disco)      │
├──────────────┤  ──▶  │                  │ swap-out
│ Proceso B    │       │  Proceso B       │
└──────────────┘       └──────────────────┘

Ventaja: permite más procesos que memoria física disponible.
Desventaja: el disco es ~1000x más lento que la RAM.
```

---

## 5.3 Memoria Virtual

La **memoria virtual** crea la ilusión de tener más memoria de la física disponible. Cada proceso cree tener acceso a toda la memoria (ej: 4 GB en 32-bit), aunque la RAM real sea menor.

```
Espacio de direcciones virtual (4 GB por proceso):
┌─────────────────────────────┐
│  Stack (crece hacia abajo)  │
│         ↓                   │
│    (espacio libre)          │
│         ↑                   │
│  Heap (crece hacia arriba)  │
├─────────────────────────────┤
│  Código + Datos             │
└─────────────────────────────┘

Solo las páginas USADAS están en RAM.
Las demás están en disco (swap).
```

---

## 5.4 Paginación

La **paginación** divide la memoria en bloques de igual tamaño llamados **páginas** (virtual) y **marcos** (física).

```
Memoria virtual (proceso):    Memoria física (RAM):
┌──────────────┐              ┌──────────────┐
│  Página 0    │ ─────────▶  │  Marco  3    │
├──────────────┤              ├──────────────┤
│  Página 1    │ ─────────▶  │  Marco  7    │
├──────────────┤              ├──────────────┤
│  Página 2    │ ─────────▶  │  Marco  1    │
├──────────────┤              ├──────────────┤
│  Página 3    │ ─────────▶  │  (en disco)  │ ← Page fault!
└──────────────┘              └──────────────┘

Tabla de páginas (mapeó virtual → físico):
  Página 0 → Marco 3
  Página 1 → Marco 7
  Página 2 → Marco 1
  Página 3 → ⚠️ no en RAM → PAGE FAULT → cargar desde disco
```

### Page Fault (Fallo de página)

```
Proceso accede a página no en RAM:
     ↓
SO intercepta el fallo (page fault)
     ↓
SO busca la página en el área de swap (disco)
     ↓
SO elige un marco para liberar (algoritmo de reemplazo)
     ↓
SO carga la página desde disco al marco liberado
     ↓
SO actualiza la tabla de páginas
     ↓
El proceso continúa como si nada
```

---

## Ejercicios sugeridos

1. Calcular fragmentacion interna y externa para un conjunto de procesos con particiones fijas.
2. Ejecutar el simulador de memoria y comparar First Fit, Best Fit y Worst Fit.
3. Explicar como funciona la paginacion con un ejemplo de tabla de paginas de 4 entradas.

## Rubrica de la unidad

| Criterio | 5 | 3 | 1 |
|----------|---|---|---|
| Comprension conceptual | Explica esquemas de memoria, fragmentacion y paginacion con precision | Explica parcialmente | Confusiones importantes |
| Implementacion / evidencia | Simulacion correcta con metricas de fragmentacion | Simulacion parcial | No ejecuta correctamente |
| Analisis de resultados | Compara algoritmos de ajuste y justifica cual es mejor segun la carga | Describe sin profundizar | Sin analisis |
| Calidad tecnica | Codigo claro, salida legible y resultados verificables | Codigo funcional | Codigo poco funcional o desordenado |

## Mini-proyecto

Disenar un experimento de asignacion de memoria con al menos 8 procesos de tamanos variados donde se compare:

1. Fragmentacion interna vs externa
2. Rendimiento de al menos 2 algoritmos de ajuste
3. Conclusion con recomendacion justificada

---

## Archivos de esta unidad

| Archivo | Descripcion |
|---------|-------------|
| [`practica/01_simulador_memoria.py`](./practica/01_simulador_memoria.py) | Simulador de particiones fijas y variables |
