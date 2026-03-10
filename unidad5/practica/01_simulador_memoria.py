# practica/01_simulador_memoria.py
# Unidad 5: Simulador de Administración de Memoria
# =================================================
# Simula particiones fijas, variables, paginación y
# algoritmos de reemplazo de páginas (FIFO, LRU, Óptimo).

from typing import List, Optional, Dict
from collections import deque, OrderedDict


# ==============================================================
# SIMULADOR DE PARTICIONES FIJAS
# ==============================================================

class ParticionFija:
    """Bloque de memoria de tamaño fijo."""
    
    def __init__(self, id_particion: int, tamanio: int):
        self.id = id_particion
        self.tamanio = tamanio
        self.proceso = None       # None = libre
        self.uso = 0
    
    @property
    def libre(self) -> bool:
        return self.proceso is None
    
    @property
    def fragmentacion_interna(self) -> int:
        return self.tamanio - self.uso if not self.libre else 0


class SimuladorParticionesFijas:
    """
    Simula la administración de memoria con particiones fijas.
    Problema principal: fragmentación interna.
    """
    
    def __init__(self, tamanios_particion: List[int]):
        """
        Args:
            tamanios_particion: Lista con el tamaño (en MB) de cada partición.
        """
        self.particiones = [
            ParticionFija(i, t) for i, t in enumerate(tamanios_particion)
        ]
    
    def asignar(self, proceso: str, tamanio: int) -> bool:
        """
        Asigna la primera partición libre con suficiente espacio.
        Política: First Fit.
        """
        for p in self.particiones:
            if p.libre and p.tamanio >= tamanio:
                p.proceso = proceso
                p.uso = tamanio
                print(f"  ✓ {proceso} ({tamanio} MB) → Partición {p.id} ({p.tamanio} MB)")
                frag = p.fragmentacion_interna
                if frag > 0:
                    print(f"    ⚠️  Fragmentación interna: {frag} MB desperdiciados")
                return True
        print(f"  ✗ {proceso} ({tamanio} MB) → Sin partición disponible")
        return False
    
    def liberar(self, proceso: str) -> bool:
        for p in self.particiones:
            if p.proceso == proceso:
                print(f"  ✓ Liberada Partición {p.id} (era de {proceso})")
                p.proceso = None
                p.uso = 0
                return True
        return False
    
    def imprimir_mapa(self):
        """Muestra el mapa de memoria."""
        print("\n  Mapa de memoria (particiones fijas):")
        total_frag = 0
        for p in self.particiones:
            estado = f"{p.proceso} ({p.uso}MB)" if not p.libre else "LIBRE"
            frag = p.fragmentacion_interna
            total_frag += frag
            barra = "█" * (p.tamanio // 10) if not p.libre else "░" * (p.tamanio // 10)
            print(f"  │ P{p.id} ({p.tamanio:3}MB) │ {barra:<20}│ {estado:<20}│ Frag: {frag}MB")
        print(f"  Total fragmentación interna: {total_frag} MB")


# ==============================================================
# SIMULADOR DE PARTICIONES VARIABLES
# ==============================================================

class BloqueMemoria:
    """Bloque de memoria de tamaño variable."""
    
    def __init__(self, inicio: int, tamanio: int, proceso: str = None):
        self.inicio = inicio
        self.tamanio = tamanio
        self.proceso = proceso
    
    @property
    def libre(self) -> bool:
        return self.proceso is None
    
    @property
    def fin(self) -> int:
        return self.inicio + self.tamanio


class SimuladorParticionesVariables:
    """
    Simula memoria con particiones de tamaño variable.
    Problema principal: fragmentación externa.
    """
    
    def __init__(self, memoria_total: int):
        self.memoria_total = memoria_total
        self.bloques: List[BloqueMemoria] = [
            BloqueMemoria(0, memoria_total)  # toda la memoria libre
        ]
    
    def asignar_first_fit(self, proceso: str, tamanio: int) -> bool:
        """First Fit: asigna en el primer hueco suficientemente grande."""
        for i, bloque in enumerate(self.bloques):
            if bloque.libre and bloque.tamanio >= tamanio:
                # Dividir el bloque
                if bloque.tamanio > tamanio:
                    resto = BloqueMemoria(bloque.inicio + tamanio,
                                          bloque.tamanio - tamanio)
                    self.bloques.insert(i + 1, resto)
                bloque.tamanio = tamanio
                bloque.proceso = proceso
                print(f"  ✓ {proceso} ({tamanio} MB) → inicio={bloque.inicio} MB")
                return True
        print(f"  ✗ {proceso} ({tamanio} MB) → Sin espacio contiguo suficiente")
        return False
    
    def liberar(self, proceso: str) -> bool:
        """Libera bloques de un proceso y los fusiona con vecinos libres."""
        for bloque in self.bloques:
            if bloque.proceso == proceso:
                bloque.proceso = None
                self._fusionar_libres()
                print(f"  ✓ Liberado: {proceso}")
                return True
        return False
    
    def _fusionar_libres(self):
        """Fusiona bloques libres adyacentes (compactación lógica)."""
        i = 0
        while i < len(self.bloques) - 1:
            actual = self.bloques[i]
            siguiente = self.bloques[i + 1]
            if actual.libre and siguiente.libre:
                actual.tamanio += siguiente.tamanio
                self.bloques.pop(i + 1)
            else:
                i += 1
    
    def fragmentacion_externa(self) -> int:
        """Calcula la fragmentación externa total."""
        return sum(b.tamanio for b in self.bloques if b.libre)
    
    def imprimir_mapa(self):
        print("\n  Mapa de memoria (particiones variables):")
        for b in self.bloques:
            estado = b.proceso if not b.libre else "LIBRE"
            bloques_vis = max(b.tamanio // 20, 1)
            barra = ("█" if not b.libre else "░") * bloques_vis
            print(f"  │ {b.inicio:4}-{b.fin:4} MB ({b.tamanio:4} MB) │ "
                  f"{barra:<25}│ {estado}")
        print(f"  Fragmentación externa total: {self.fragmentacion_externa()} MB")


# ==============================================================
# SIMULADOR DE PAGINACIÓN Y REEMPLAZO DE PÁGINAS
# ==============================================================

class SimuladorPaginacion:
    """
    Simula el sistema de paginación con diferentes algoritmos de reemplazo.
    
    Algoritmos implementados:
    - FIFO (First In, First Out): reemplaza la página más antigua en RAM.
    - LRU (Least Recently Used): reemplaza la página menos usada recientemente.
    - Óptimo: reemplaza la página que no se usará por más tiempo (teórico).
    """
    
    def __init__(self, n_marcos: int):
        """
        Args:
            n_marcos: Número de marcos físicos de RAM disponibles.
        """
        self.n_marcos = n_marcos
        self.page_faults = 0
        self.page_hits = 0
    
    def simular_fifo(self, referencias: List[int]) -> Dict:
        """Algoritmo FIFO de reemplazo de páginas."""
        marcos = []
        cola = deque()  # orden de llegada
        historial = []
        self.page_faults = self.page_hits = 0
        
        for pagina in referencias:
            if pagina in marcos:
                self.page_hits += 1
                evento = "HIT "
            else:
                self.page_faults += 1
                evento = "FAULT"
                if len(marcos) < self.n_marcos:
                    marcos.append(pagina)
                    cola.append(pagina)
                else:
                    victima = cola.popleft()
                    marcos[marcos.index(victima)] = pagina
                    cola.append(pagina)
            
            historial.append((pagina, list(marcos), evento))
        
        return {"historial": historial, "faults": self.page_faults, "hits": self.page_hits}
    
    def simular_lru(self, referencias: List[int]) -> Dict:
        """Algoritmo LRU de reemplazo de páginas."""
        marcos = OrderedDict()  # {pagina: orden_uso}
        historial = []
        self.page_faults = self.page_hits = 0
        
        for pagina in referencias:
            if pagina in marcos:
                self.page_hits += 1
                marcos.move_to_end(pagina)  # marcar como reciente
                evento = "HIT "
            else:
                self.page_faults += 1
                evento = "FAULT"
                if len(marcos) >= self.n_marcos:
                    marcos.popitem(last=False)  # quitar el menos reciente
                marcos[pagina] = True
            
            historial.append((pagina, list(marcos.keys()), evento))
        
        return {"historial": historial, "faults": self.page_faults, "hits": self.page_hits}
    
    def simular_optimo(self, referencias: List[int]) -> Dict:
        """Algoritmo Óptimo (teórico, requiere conocer el futuro)."""
        marcos = []
        historial = []
        self.page_faults = self.page_hits = 0
        
        for idx, pagina in enumerate(referencias):
            if pagina in marcos:
                self.page_hits += 1
                evento = "HIT "
            else:
                self.page_faults += 1
                evento = "FAULT"
                if len(marcos) < self.n_marcos:
                    marcos.append(pagina)
                else:
                    # Encontrar la página que se usará más tarde en el futuro
                    futuro = referencias[idx + 1:]
                    
                    def proximo_uso(p):
                        try:
                            return futuro.index(p)
                        except ValueError:
                            return float('inf')  # no se usa más → reemplazar esta
                    
                    victima = max(marcos, key=proximo_uso)
                    marcos[marcos.index(victima)] = pagina
            
            historial.append((pagina, list(marcos), evento))
        
        return {"historial": historial, "faults": self.page_faults, "hits": self.page_hits}
    
    def imprimir_resultado(self, nombre: str, resultado: Dict):
        """Imprime tabla de resultados de un algoritmo."""
        print(f"\n  === {nombre} ===")
        print(f"  {'Ref':<5}", end="")
        for i in range(self.n_marcos):
            print(f"  Marco{i}", end="")
        print(f"  {'Evento'}")
        print(f"  {'-'*50}")
        
        for ref, marcos, evento in resultado["historial"]:
            print(f"  {ref:<5}", end="")
            for i in range(self.n_marcos):
                val = str(marcos[i]) if i < len(marcos) else "-"
                print(f"  {val:<7}", end="")
            print(f"  {'⚡' if evento=='FAULT' else '✓ '} {evento}")
        
        total = resultado["faults"] + resultado["hits"]
        print(f"\n  Page Faults: {resultado['faults']}/{total}  "
              f"Page Hits: {resultado['hits']}/{total}  "
              f"Tasa de fallos: {resultado['faults']/total*100:.1f}%")


# ==============================================================
# DEMO
# ==============================================================

if __name__ == "__main__":
    print("\n" + "🖥️ " * 20)
    print("  PRÁCTICA: ADMINISTRACIÓN DE MEMORIA")
    print("  Unidad 5 — Sistemas Operativos")
    print("🖥️ " * 20)
    
    # ---- Particiones Fijas ----
    print("\n" + "="*55)
    print("  1. PARTICIONES FIJAS")
    print("="*55)
    
    sim_fijas = SimuladorParticionesFijas([100, 64, 200, 128])
    sim_fijas.asignar("Word", 50)
    sim_fijas.asignar("Chrome", 120)
    sim_fijas.asignar("Python", 30)
    sim_fijas.imprimir_mapa()
    
    # ---- Particiones Variables ----
    print("\n" + "="*55)
    print("  2. PARTICIONES VARIABLES")
    print("="*55)
    
    sim_var = SimuladorParticionesVariables(500)
    sim_var.asignar_first_fit("ProcA", 100)
    sim_var.asignar_first_fit("ProcB", 80)
    sim_var.asignar_first_fit("ProcC", 150)
    sim_var.imprimir_mapa()
    
    print("\n  Liberando ProcB (crea hueco)...")
    sim_var.liberar("ProcB")
    sim_var.imprimir_mapa()
    
    # ---- Paginación y Reemplazo ----
    print("\n" + "="*55)
    print("  3. REEMPLAZO DE PÁGINAS (3 marcos de RAM)")
    print("="*55)
    
    referencias = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    print(f"\n  Secuencia de referencias: {referencias}")
    
    sim_pag = SimuladorPaginacion(n_marcos=3)
    
    r_fifo   = sim_pag.simular_fifo(referencias)
    r_lru    = sim_pag.simular_lru(referencias)
    r_optimo = sim_pag.simular_optimo(referencias)
    
    sim_pag.imprimir_resultado("FIFO", r_fifo)
    sim_pag.imprimir_resultado("LRU", r_lru)
    sim_pag.imprimir_resultado("ÓPTIMO (teórico)", r_optimo)
    
    print(f"\n  Comparativa de Page Faults:")
    print(f"    FIFO   : {r_fifo['faults']} fallos")
    print(f"    LRU    : {r_lru['faults']} fallos")
    print(f"    Óptimo : {r_optimo['faults']} fallos  ← cota inferior teórica")
