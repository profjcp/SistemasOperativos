# practica/02_deadlock.py
# Unidad 4: Simulación de Deadlock y Algoritmo del Banquero
# ==========================================================

from typing import List, Dict, Optional


# ==============================================================
# SIMULACIÓN BÁSICA DE DEADLOCK
# ==============================================================

class Recurso:
    """Representa un recurso del sistema (impresora, disco, etc.)."""
    
    def __init__(self, nombre: str, instancias: int = 1):
        self.nombre = nombre
        self.instancias_totales = instancias
        self.instancias_disponibles = instancias
        self.asignado_a: List[str] = []
    
    def __repr__(self):
        return f"Recurso({self.nombre}, disponibles={self.instancias_disponibles}/{self.instancias_totales})"


class ProcesoBanquero:
    """Proceso para el Algoritmo del Banquero."""
    
    def __init__(self, pid: str, n_recursos: int):
        self.pid = pid
        self.asignado = [0] * n_recursos    # recursos actualmente asignados
        self.maximo = [0] * n_recursos      # máximo que puede necesitar
        self.necesita = [0] * n_recursos    # máximo - asignado
    
    def calcular_necesidad(self):
        for i in range(len(self.maximo)):
            self.necesita[i] = self.maximo[i] - self.asignado[i]


class SimuladorDeadlock:
    """
    Simula un escenario de deadlock con recursos y procesos.
    Visualiza el grafo de asignación de recursos.
    """
    
    def __init__(self):
        self.recursos: Dict[str, Recurso] = {}
        self.asignaciones: Dict[str, List[str]] = {}   # proceso → [recursos que tiene]
        self.solicitudes: Dict[str, List[str]] = {}    # proceso → [recursos que espera]
    
    def agregar_recurso(self, nombre: str, instancias: int = 1):
        self.recursos[nombre] = Recurso(nombre, instancias)
    
    def agregar_proceso(self, pid: str):
        self.asignaciones[pid] = []
        self.solicitudes[pid] = []
    
    def asignar(self, pid: str, recurso: str) -> bool:
        """Asigna un recurso a un proceso."""
        if recurso in self.recursos and self.recursos[recurso].instancias_disponibles > 0:
            self.recursos[recurso].instancias_disponibles -= 1
            self.recursos[recurso].asignado_a.append(pid)
            self.asignaciones[pid].append(recurso)
            return True
        return False
    
    def solicitar(self, pid: str, recurso: str):
        """Registra que un proceso está esperando un recurso."""
        if recurso not in self.solicitudes[pid]:
            self.solicitudes[pid].append(recurso)
    
    def detectar_deadlock(self) -> Optional[List[str]]:
        """
        Detecta deadlock buscando un ciclo en el grafo de espera.
        
        Returns:
            Lista de procesos en deadlock, o None si no hay deadlock.
        """
        # Construir grafo: proceso → proceso que tiene el recurso que necesita
        grafo_espera: Dict[str, List[str]] = {pid: [] for pid in self.asignaciones}
        
        for pid, recursos_esperados in self.solicitudes.items():
            for recurso in recursos_esperados:
                # ¿Quién tiene este recurso?
                if recurso in self.recursos:
                    for otro_pid in self.recursos[recurso].asignado_a:
                        if otro_pid != pid:
                            grafo_espera[pid].append(otro_pid)
        
        # Detectar ciclo con DFS
        def tiene_ciclo(nodo, visitados, en_pila):
            visitados.add(nodo)
            en_pila.add(nodo)
            
            for vecino in grafo_espera.get(nodo, []):
                if vecino not in visitados:
                    resultado = tiene_ciclo(vecino, visitados, en_pila)
                    if resultado:
                        return resultado
                elif vecino in en_pila:
                    return list(en_pila)
            
            en_pila.discard(nodo)
            return None
        
        visitados = set()
        for nodo in grafo_espera:
            if nodo not in visitados:
                ciclo = tiene_ciclo(nodo, visitados, set())
                if ciclo:
                    return ciclo
        return None
    
    def imprimir_estado(self):
        """Imprime el estado actual del sistema."""
        print("\n  Estado del sistema:")
        print(f"\n  Recursos:")
        for nombre, r in self.recursos.items():
            print(f"    {nombre}: {r.instancias_disponibles}/{r.instancias_totales} disponibles"
                  f"  → asignado a: {r.asignado_a or 'nadie'}")
        
        print(f"\n  Procesos:")
        for pid in self.asignaciones:
            tiene = self.asignaciones[pid] or ['nada']
            espera = self.solicitudes[pid] or ['nada']
            print(f"    {pid}: tiene={tiene}, espera={espera}")
    
    def imprimir_grafo_texto(self):
        """Visualiza el grafo de asignación en modo texto."""
        print("\n  Grafo de asignación de recursos:")
        print("  (P=proceso, R=recurso, →=asignado, ?→=solicita)")
        for pid, recursos in self.asignaciones.items():
            for r in recursos:
                print(f"    R:{r} ──────────▶ P:{pid}  (asignado)")
        for pid, recursos in self.solicitudes.items():
            for r in recursos:
                print(f"    P:{pid} ──?──────▶ R:{r}  (solicitando)")


# ==============================================================
# ALGORITMO DEL BANQUERO
# ==============================================================

class AlgoritmoBanquero:
    """
    Implementa el Algoritmo del Banquero de Dijkstra.
    
    Solo asigna recursos si el estado resultante es SEGURO.
    Un estado es seguro si existe al menos una secuencia en la que
    todos los procesos pueden completarse.
    
    Analogía: un banquero que solo presta dinero si puede recuperarlo.
    """
    
    def __init__(self, disponibles: List[int], nombre_recursos: List[str] = None):
        """
        Args:
            disponibles: Instancias disponibles de cada recurso.
            nombre_recursos: Nombres de los recursos para mostrar.
        """
        self.disponibles = list(disponibles)
        self.n_recursos = len(disponibles)
        self.nombre_recursos = nombre_recursos or [f"R{i}" for i in range(self.n_recursos)]
        self.procesos: List[ProcesoBanquero] = []
    
    def agregar_proceso(self, pid: str, asignado: List[int], maximo: List[int]):
        """
        Agrega un proceso al sistema.
        
        Args:
            pid: Identificador del proceso.
            asignado: Recursos actualmente asignados.
            maximo: Máximos recursos que el proceso puede necesitar.
        """
        p = ProcesoBanquero(pid, self.n_recursos)
        p.asignado = list(asignado)
        p.maximo = list(maximo)
        p.calcular_necesidad()
        self.procesos.append(p)
    
    def imprimir_tablas(self):
        """Muestra las tablas de asignación, máximo y necesidad."""
        r = self.nombre_recursos
        header_r = "  ".join(r)
        
        print(f"\n  {'PID':<6} Asignado({header_r})  Máximo({header_r})  Necesita({header_r})")
        print(f"  {'-'*65}")
        
        for p in self.procesos:
            asig = " ".join(f"{v:2}" for v in p.asignado)
            maxi = " ".join(f"{v:2}" for v in p.maximo)
            nece = " ".join(f"{v:2}" for v in p.necesita)
            print(f"  {p.pid:<6} {asig:<20} {maxi:<20} {nece}")
        
        disp = " ".join(f"{v:2}" for v in self.disponibles)
        print(f"\n  Disponibles: {disp}  ({', '.join(f'{r[i]}={self.disponibles[i]}' for i in range(self.n_recursos))})")
    
    def encontrar_secuencia_segura(self) -> Optional[List[str]]:
        """
        Ejecuta el algoritmo del banquero para encontrar una secuencia segura.
        
        Returns:
            Lista de PIDs en orden seguro, o None si no existe secuencia segura.
        """
        trabajo = list(self.disponibles)
        finalizado = [False] * len(self.procesos)
        secuencia = []
        
        while len(secuencia) < len(self.procesos):
            encontrado = False
            
            for i, p in enumerate(self.procesos):
                if not finalizado[i]:
                    # ¿El proceso puede ejecutarse con los recursos disponibles?
                    puede_ejecutar = all(
                        p.necesita[j] <= trabajo[j]
                        for j in range(self.n_recursos)
                    )
                    
                    if puede_ejecutar:
                        # Simular que el proceso termina y libera sus recursos
                        for j in range(self.n_recursos):
                            trabajo[j] += p.asignado[j]
                        finalizado[i] = True
                        secuencia.append(p.pid)
                        encontrado = True
                        break
            
            if not encontrado:
                return None  # No hay secuencia segura → estado inseguro
        
        return secuencia
    
    def solicitar_recursos(self, pid: str, solicitud: List[int]) -> bool:
        """
        Procesa una solicitud de recursos usando el Algoritmo del Banquero.
        Solo asigna si el estado resultante es seguro.
        
        Returns:
            True si la solicitud fue concedida, False si fue denegada.
        """
        proceso = next((p for p in self.procesos if p.pid == pid), None)
        if not proceso:
            return False
        
        # Verificar que la solicitud no excede la necesidad declarada
        for j in range(self.n_recursos):
            if solicitud[j] > proceso.necesita[j]:
                print(f"  ✗ ERROR: {pid} solicitó más de lo declarado como máximo")
                return False
        
        # Verificar disponibilidad
        for j in range(self.n_recursos):
            if solicitud[j] > self.disponibles[j]:
                print(f"  ⏸ {pid} debe esperar (recursos insuficientes)")
                return False
        
        # Simular asignación temporal
        for j in range(self.n_recursos):
            self.disponibles[j] -= solicitud[j]
            proceso.asignado[j] += solicitud[j]
            proceso.necesita[j] -= solicitud[j]
        
        # Verificar si el nuevo estado es seguro
        secuencia = self.encontrar_secuencia_segura()
        
        if secuencia:
            print(f"  ✓ Solicitud CONCEDIDA a {pid}")
            print(f"    Secuencia segura encontrada: {' → '.join(secuencia)}")
            return True
        else:
            # Revertir: el estado no es seguro
            for j in range(self.n_recursos):
                self.disponibles[j] += solicitud[j]
                proceso.asignado[j] -= solicitud[j]
                proceso.necesita[j] += solicitud[j]
            print(f"  ✗ Solicitud DENEGADA a {pid} (causaría estado inseguro)")
            return False


# ==============================================================
# DEMO
# ==============================================================

def demo_deadlock():
    print("=" * 60)
    print("  SIMULACIÓN DE DEADLOCK")
    print("=" * 60)
    
    sim = SimuladorDeadlock()
    
    # Recursos del sistema
    sim.agregar_recurso("Impresora")
    sim.agregar_recurso("Scanner")
    sim.agregar_recurso("Disco")
    
    # Procesos
    for pid in ["P1", "P2", "P3"]:
        sim.agregar_proceso(pid)
    
    # Asignaciones actuales
    sim.asignar("P1", "Impresora")   # P1 tiene la impresora
    sim.asignar("P2", "Scanner")     # P2 tiene el scanner
    sim.asignar("P3", "Disco")       # P3 tiene el disco
    
    # Solicitudes (crean el ciclo → deadlock)
    sim.solicitar("P1", "Scanner")   # P1 espera el scanner (que tiene P2)
    sim.solicitar("P2", "Disco")     # P2 espera el disco (que tiene P3)
    sim.solicitar("P3", "Impresora") # P3 espera la impresora (que tiene P1)
    
    sim.imprimir_estado()
    sim.imprimir_grafo_texto()
    
    deadlock = sim.detectar_deadlock()
    if deadlock:
        print(f"\n  ⚠️  DEADLOCK DETECTADO")
        print(f"  Procesos en deadlock: {deadlock}")
        print(f"  Solución: terminar uno de los procesos para romper el ciclo.")
    else:
        print(f"\n  ✅ No se detectó deadlock.")


def demo_banquero():
    print("\n" + "=" * 60)
    print("  ALGORITMO DEL BANQUERO")
    print("=" * 60)
    print("""
  Analogía: Un banco tiene reservas de dinero (recursos).
  Solo presta si, en el peor caso, puede recuperar todo.
  """)
    
    # Ejemplo clásico de Tanenbaum
    # Recursos: A=10, B=5, C=7 instancias totales
    # Actualmente disponibles: A=3, B=3, C=2
    banquero = AlgoritmoBanquero(
        disponibles=[3, 3, 2],
        nombre_recursos=["A", "B", "C"]
    )
    
    # Procesos: (pid, asignado, máximo)
    banquero.agregar_proceso("P0", asignado=[0,1,0], maximo=[7,5,3])
    banquero.agregar_proceso("P1", asignado=[2,0,0], maximo=[3,2,2])
    banquero.agregar_proceso("P2", asignado=[3,0,2], maximo=[9,0,2])
    banquero.agregar_proceso("P3", asignado=[2,1,1], maximo=[2,2,2])
    banquero.agregar_proceso("P4", asignado=[0,0,2], maximo=[4,3,3])
    
    banquero.imprimir_tablas()
    
    secuencia = banquero.encontrar_secuencia_segura()
    if secuencia:
        print(f"\n  ✅ Estado SEGURO")
        print(f"  Secuencia segura: {' → '.join(secuencia)}")
    else:
        print(f"\n  ⚠️  Estado INSEGURO — posible deadlock")
    
    print(f"\n  Simulando solicitudes de recursos:")
    
    # Solicitud segura: P1 pide (1,0,2)
    print(f"\n  P1 solicita [1, 0, 2]:")
    banquero.solicitar_recursos("P1", [1, 0, 2])
    
    # Solicitud que causaría estado inseguro
    print(f"\n  P4 solicita [3, 3, 0]:")
    banquero.solicitar_recursos("P4", [3, 3, 0])


if __name__ == "__main__":
    print("\n" + "🖥️ " * 25)
    print("  PRÁCTICA: DEADLOCK Y ALGORITMO DEL BANQUERO")
    print("  Unidad 4 — Sistemas Operativos")
    print("🖥️ " * 25)
    
    demo_deadlock()
    demo_banquero()
