# practica/01_simulador_planificacion.py
# Unidad 3: Simulador de Algoritmos de Planificación de Procesos
# ==============================================================
# Implementa FCFS, SJF y Round Robin con diagrama de Gantt.

from typing import List
from copy import deepcopy


class Proceso:
    """Representa un proceso con sus datos de planificación."""
    
    def __init__(self, pid: str, llegada: int, rafaga: int, prioridad: int = 0):
        """
        Args:
            pid: Identificador del proceso (P1, P2, etc.)
            llegada: Tiempo de llegada a la cola.
            rafaga: Tiempo de CPU que necesita (burst time).
            prioridad: Número de prioridad (menor = más prioritario).
        """
        self.pid = pid
        self.llegada = llegada
        self.rafaga = rafaga
        self.rafaga_restante = rafaga
        self.prioridad = prioridad
        
        # Resultados calculados por el planificador
        self.inicio = -1
        self.fin = -1
        self.tiempo_espera = 0
        self.tiempo_retorno = 0
        self.tiempo_respuesta = -1
    
    def __repr__(self):
        return f"Proceso({self.pid}, llegada={self.llegada}, ráfaga={self.rafaga})"


def separador(titulo: str, ancho: int = 60) -> None:
    print(f"\n{'═'*ancho}")
    print(f"  {titulo}")
    print(f"{'═'*ancho}")


def imprimir_gantt(gantt: list, escala: int = 1) -> None:
    """Imprime el diagrama de Gantt."""
    print("\n  Diagrama de Gantt:")
    
    # Línea superior
    linea = "  |"
    for pid, duracion in gantt:
        etiqueta = f" {pid} "
        espacio = max(duracion * escala, len(etiqueta))
        linea += etiqueta.center(espacio) + "|"
    print(linea)
    
    # Línea de tiempos
    tiempo = "  "
    t = 0
    for pid, duracion in gantt:
        tiempo += str(t).ljust(max(duracion * escala + 1, len(f" {pid} ") + 1))
        t += duracion
    tiempo += str(t)
    print(tiempo)


def calcular_metricas(procesos: List[Proceso]) -> None:
    """Calcula e imprime las métricas de rendimiento."""
    print(f"\n  {'PID':<6} {'Llegada':<10} {'Ráfaga':<9} {'Inicio':<8} {'Fin':<6} "
          f"{'Espera':<9} {'Retorno':<10} {'Respuesta'}")
    print(f"  {'-'*72}")
    
    total_espera = 0
    total_retorno = 0
    
    for p in procesos:
        p.tiempo_retorno = p.fin - p.llegada
        p.tiempo_espera = p.tiempo_retorno - p.rafaga
        total_espera += p.tiempo_espera
        total_retorno += p.tiempo_retorno
        print(f"  {p.pid:<6} {p.llegada:<10} {p.rafaga:<9} {p.inicio:<8} {p.fin:<6} "
              f"{p.tiempo_espera:<9} {p.tiempo_retorno:<10} {p.tiempo_respuesta}")
    
    n = len(procesos)
    print(f"\n  Tiempo promedio de espera  : {total_espera/n:.2f} ms")
    print(f"  Tiempo promedio de retorno : {total_retorno/n:.2f} ms")


# ================================================================
# ALGORITMO FCFS — First Come First Served
# ================================================================

def fcfs(procesos_input: List[Proceso]) -> None:
    """
    Simula el algoritmo FCFS.
    
    Los procesos se atienden en orden de llegada.
    No hay preempción: una vez que empieza, no para hasta terminar.
    """
    separador("FCFS — First Come First Served")
    
    procesos = deepcopy(procesos_input)
    procesos.sort(key=lambda p: (p.llegada, p.pid))
    
    gantt = []
    tiempo_actual = 0
    
    for p in procesos:
        # Si la CPU está ociosa, avanza al tiempo de llegada del proceso
        if tiempo_actual < p.llegada:
            gantt.append(("idle", p.llegada - tiempo_actual))
            tiempo_actual = p.llegada
        
        p.inicio = tiempo_actual
        p.tiempo_respuesta = p.inicio - p.llegada
        gantt.append((p.pid, p.rafaga))
        tiempo_actual += p.rafaga
        p.fin = tiempo_actual
    
    imprimir_gantt(gantt)
    calcular_metricas(procesos)
    
    print(f"\n  Nota: FCFS puede causar 'efecto convoy' si hay")
    print(f"  procesos largos al inicio de la cola.")


# ================================================================
# ALGORITMO SJF — Shortest Job First
# ================================================================

def sjf(procesos_input: List[Proceso]) -> None:
    """
    Simula el algoritmo SJF no-preemptivo.
    
    De todos los procesos listos, elige el de menor tiempo de ráfaga.
    """
    separador("SJF — Shortest Job First (No preemptivo)")
    
    pendientes = deepcopy(procesos_input)
    completados = []
    gantt = []
    tiempo_actual = 0
    
    while pendientes or True:
        # Procesos que ya llegaron
        listos = [p for p in pendientes if p.llegada <= tiempo_actual]
        
        if not listos:
            if not pendientes:
                break
            # CPU ociosa: avanzar al próximo proceso
            prox_llegada = min(p.llegada for p in pendientes)
            gantt.append(("idle", prox_llegada - tiempo_actual))
            tiempo_actual = prox_llegada
            continue
        
        # Elegir el proceso con menor ráfaga
        listos.sort(key=lambda p: (p.rafaga, p.llegada))
        elegido = listos[0]
        pendientes.remove(elegido)
        
        elegido.inicio = tiempo_actual
        elegido.tiempo_respuesta = elegido.inicio - elegido.llegada
        gantt.append((elegido.pid, elegido.rafaga))
        tiempo_actual += elegido.rafaga
        elegido.fin = tiempo_actual
        completados.append(elegido)
    
    imprimir_gantt(gantt)
    calcular_metricas(completados)
    
    print(f"\n  Nota: SJF minimiza el tiempo promedio de espera,")
    print(f"  pero puede causar inanición en procesos largos.")


# ================================================================
# ALGORITMO ROUND ROBIN
# ================================================================

def round_robin(procesos_input: List[Proceso], quantum: int) -> None:
    """
    Simula el algoritmo Round Robin.
    
    Cada proceso ejecuta como máximo 'quantum' ms.
    Si no termina, va al final de la cola de listos.
    
    Args:
        quantum: Tiempo máximo de CPU por turno.
    """
    separador(f"ROUND ROBIN — Quantum = {quantum} ms")
    
    procesos = deepcopy(procesos_input)
    for p in procesos:
        p.rafaga_restante = p.rafaga
    
    procesos.sort(key=lambda p: p.llegada)
    
    gantt = []
    cola = []
    tiempo_actual = 0
    pendientes = list(procesos)
    cambios_contexto = 0
    
    # Agregar los que llegan en t=0
    llegados = [p for p in pendientes if p.llegada <= tiempo_actual]
    for p in llegados:
        cola.append(p)
        pendientes.remove(p)
    
    while cola or pendientes:
        if not cola:
            # CPU ociosa
            prox = min(p.llegada for p in pendientes)
            gantt.append(("idle", prox - tiempo_actual))
            tiempo_actual = prox
            llegados = [p for p in pendientes if p.llegada <= tiempo_actual]
            for p in llegados:
                cola.append(p)
                pendientes.remove(p)
            continue
        
        proceso = cola.pop(0)
        
        if proceso.tiempo_respuesta == -1:
            proceso.tiempo_respuesta = tiempo_actual - proceso.llegada
        
        if proceso.inicio == -1:
            proceso.inicio = tiempo_actual
        
        # Ejecutar por quantum o hasta terminar
        ejecutar = min(quantum, proceso.rafaga_restante)
        gantt.append((proceso.pid, ejecutar))
        tiempo_actual += ejecutar
        proceso.rafaga_restante -= ejecutar
        cambios_contexto += 1
        
        # Agregar nuevos procesos que llegaron durante esta ejecución
        llegados = [p for p in pendientes if p.llegada <= tiempo_actual]
        for p in llegados:
            cola.append(p)
            pendientes.remove(p)
        
        if proceso.rafaga_restante > 0:
            cola.append(proceso)   # vuelve al final de la cola
        else:
            proceso.fin = tiempo_actual
    
    imprimir_gantt(gantt)
    calcular_metricas(procesos)
    
    print(f"\n  Cambios de contexto: {cambios_contexto}")
    print(f"  Nota: quantum pequeño → más cambios de contexto (overhead).")
    print(f"        quantum grande  → se comporta como FCFS.")


# ================================================================
# COMPARATIVA INTERACTIVA
# ================================================================

def comparar_algoritmos(procesos: List[Proceso]) -> None:
    """Ejecuta los 3 algoritmos y muestra resultados comparativos."""
    
    print("\n" + "🖥️ " * 25)
    print("  SIMULADOR DE PLANIFICACIÓN DE PROCESOS")
    print("  Unidad 3 — Sistemas Operativos")
    print("🖥️ " * 25)
    
    print("\n  Procesos a planificar:")
    print(f"  {'PID':<6} {'Llegada':<10} {'Ráfaga'}")
    print(f"  {'-'*28}")
    for p in procesos:
        print(f"  {p.pid:<6} {p.llegada:<10} {p.rafaga}")
    
    fcfs(procesos)
    sjf(procesos)
    round_robin(procesos, quantum=4)
    round_robin(procesos, quantum=2)
    
    print(f"\n{'═'*60}")
    print("  RESUMEN CONCEPTUAL")
    print(f"{'═'*60}")
    print("  FCFS  : Justo en orden de llegada. Simple. Puede ser lento.")
    print("  SJF   : Óptimo en promedio. Difícil de implementar (¿cómo")
    print("          saber la ráfaga antes de ejecutar?).")
    print("  RR    : Equitativo. Ideal para sistemas interactivos.")
    print("          El quantum define el balance entre respuesta y overhead.")


# ================================================================
# MAIN
# ================================================================

if __name__ == "__main__":
    # Ejemplo clásico del libro de Tanenbaum
    procesos_ejemplo = [
        Proceso("P1", llegada=0, rafaga=24),
        Proceso("P2", llegada=1, rafaga=3),
        Proceso("P3", llegada=2, rafaga=3),
    ]
    
    comparar_algoritmos(procesos_ejemplo)
    
    print(f"\n{'═'*60}")
    print("  SEGUNDO EJEMPLO — Procesos con distintos tiempos de llegada")
    print(f"{'═'*60}")
    
    procesos_2 = [
        Proceso("A", llegada=0, rafaga=8),
        Proceso("B", llegada=2, rafaga=4),
        Proceso("C", llegada=4, rafaga=9),
        Proceso("D", llegada=5, rafaga=5),
    ]
    
    fcfs(procesos_2)
    sjf(procesos_2)
    round_robin(procesos_2, quantum=3)
