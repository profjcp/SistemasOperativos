# practica/01_gestion_archivos.py
# Unidad 6: Gestión de Archivos y Simulador FAT
# ===============================================
# Parte 1: Operaciones reales sobre el sistema de archivos con Python.
# Parte 2: Simulador de la FAT (File Allocation Table).

import os
import shutil
import json
import hashlib
import datetime
from typing import List, Dict, Optional


# ==============================================================
# PARTE 1: GESTIÓN REAL DE ARCHIVOS CON PYTHON
# ==============================================================

class GestorArchivos:
    """
    Gestor de archivos y directorios usando el módulo os de Python.
    Demuestra cómo el SO expone las operaciones de sistema de archivos.
    """
    
    def __init__(self, directorio_base: str = "/tmp/practica_so"):
        self.base = directorio_base
        os.makedirs(self.base, exist_ok=True)
    
    def crear_directorio(self, nombre: str) -> str:
        """Crea un directorio. Equivale a: mkdir nombre"""
        ruta = os.path.join(self.base, nombre)
        os.makedirs(ruta, exist_ok=True)
        print(f"  ✓ Directorio creado: {ruta}")
        return ruta
    
    def crear_archivo(self, nombre: str, contenido: str = "") -> str:
        """Crea un archivo con contenido. Equivale a: echo contenido > nombre"""
        ruta = os.path.join(self.base, nombre)
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write(contenido)
        print(f"  ✓ Archivo creado: {ruta} ({len(contenido.encode())} bytes)")
        return ruta
    
    def leer_archivo(self, nombre: str) -> str:
        """Lee un archivo. Equivale a: cat nombre o type nombre"""
        ruta = os.path.join(self.base, nombre)
        with open(ruta, 'r', encoding='utf-8') as f:
            return f.read()
    
    def copiar(self, origen: str, destino: str) -> None:
        """Copia un archivo. Equivale a: copy origen destino"""
        ruta_origen = os.path.join(self.base, origen)
        ruta_destino = os.path.join(self.base, destino)
        shutil.copy2(ruta_origen, ruta_destino)
        print(f"  ✓ Copiado: {origen} → {destino}")
    
    def mover(self, origen: str, destino: str) -> None:
        """Mueve/renombra un archivo. Equivale a: move o rename"""
        ruta_origen = os.path.join(self.base, origen)
        ruta_destino = os.path.join(self.base, destino)
        shutil.move(ruta_origen, ruta_destino)
        print(f"  ✓ Movido: {origen} → {destino}")
    
    def eliminar(self, nombre: str) -> None:
        """Elimina archivo o directorio. Equivale a: del o rmdir"""
        ruta = os.path.join(self.base, nombre)
        if os.path.isdir(ruta):
            shutil.rmtree(ruta)
            print(f"  ✓ Directorio eliminado: {nombre}")
        else:
            os.remove(ruta)
            print(f"  ✓ Archivo eliminado: {nombre}")
    
    def listar(self, subdirectorio: str = "") -> List[Dict]:
        """Lista archivos y directorios con metadata. Equivale a: dir o ls -la"""
        ruta = os.path.join(self.base, subdirectorio)
        entradas = []
        
        print(f"\n  Listado de: {ruta}")
        print(f"  {'Tipo':<5} {'Nombre':<25} {'Tamaño':>10} {'Modificado'}")
        print(f"  {'-'*65}")
        
        for nombre in sorted(os.listdir(ruta)):
            ruta_completa = os.path.join(ruta, nombre)
            stat = os.stat(ruta_completa)
            es_dir = os.path.isdir(ruta_completa)
            tamanio = stat.st_size if not es_dir else 0
            modif = datetime.datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M")
            tipo = "📁 DIR" if es_dir else "📄 FILE"
            
            print(f"  {tipo:<5} {nombre:<25} {tamanio:>10} {modif}")
            entradas.append({
                "nombre": nombre,
                "tipo": "directorio" if es_dir else "archivo",
                "tamanio": tamanio,
                "modificado": modif
            })
        
        return entradas
    
    def obtener_metadata(self, nombre: str) -> Dict:
        """Obtiene metadata completa de un archivo."""
        ruta = os.path.join(self.base, nombre)
        stat = os.stat(ruta)
        
        # Calcular hash MD5 del contenido
        md5 = "N/A (directorio)"
        if os.path.isfile(ruta):
            with open(ruta, 'rb') as f:
                md5 = hashlib.md5(f.read()).hexdigest()
        
        return {
            "nombre": nombre,
            "tamanio_bytes": stat.st_size,
            "creado": datetime.datetime.fromtimestamp(stat.st_ctime).isoformat(),
            "modificado": datetime.datetime.fromtimestamp(stat.st_mtime).isoformat(),
            "permisos_oct": oct(stat.st_mode)[-4:],
            "md5": md5,
            "es_directorio": os.path.isdir(ruta)
        }
    
    def buscar(self, patron: str) -> List[str]:
        """Busca archivos por nombre (búsqueda recursiva). Equivale a: find"""
        import fnmatch
        encontrados = []
        for raiz, dirs, archivos in os.walk(self.base):
            for nombre in archivos + dirs:
                if fnmatch.fnmatch(nombre.lower(), patron.lower()):
                    ruta_rel = os.path.relpath(os.path.join(raiz, nombre), self.base)
                    encontrados.append(ruta_rel)
        return encontrados
    
    def limpiar(self):
        """Elimina todo el directorio de práctica."""
        shutil.rmtree(self.base, ignore_errors=True)


# ==============================================================
# PARTE 2: SIMULADOR DE FAT (File Allocation Table)
# ==============================================================

class SimuladorFAT:
    """
    Simula la FAT16/FAT32: tabla que registra qué clústeres
    pertenecen a qué archivos.
    
    Conceptos:
    - Clúster: unidad mínima de asignación en disco
    - FAT: tabla que mapea cada clúster al siguiente del mismo archivo
    - Directorio raíz: tabla de entradas de archivos/carpetas
    - EOF: marcador de fin de archivo en la FAT
    """
    
    FREE     = 0         # clúster libre
    EOF      = -1        # fin de archivo
    BAD      = -2        # clúster dañado
    
    def __init__(self, n_clusteres: int, bytes_por_cluster: int = 4096):
        self.n_clusteres = n_clusteres
        self.bytes_por_cluster = bytes_por_cluster
        self.fat = [self.FREE] * n_clusteres
        self.fat[0] = -3   # Reservado (boot sector)
        self.fat[1] = -3   # Reservado (FAT copy)
        self.directorio: Dict[str, Dict] = {}
    
    def _clusters_necesarios(self, tamanio_bytes: int) -> int:
        """Calcula cuántos clústeres necesita un archivo."""
        return max(1, (tamanio_bytes + self.bytes_por_cluster - 1) // self.bytes_por_cluster)
    
    def _clusters_libres(self) -> List[int]:
        return [i for i, v in enumerate(self.fat) if v == self.FREE]
    
    def crear_archivo(self, nombre: str, tamanio_bytes: int) -> bool:
        """
        Simula crear un archivo: asigna clústeres y actualiza la FAT.
        """
        if nombre in self.directorio:
            print(f"  ✗ '{nombre}' ya existe")
            return False
        
        n = self._clusters_necesarios(tamanio_bytes)
        libres = self._clusters_libres()
        
        if len(libres) < n:
            print(f"  ✗ No hay espacio: necesito {n} clústeres, hay {len(libres)}")
            return False
        
        # Asignar los primeros n clústeres libres (puede no ser contiguo)
        asignados = libres[:n]
        
        # Construir cadena en la FAT
        for i in range(len(asignados) - 1):
            self.fat[asignados[i]] = asignados[i + 1]
        self.fat[asignados[-1]] = self.EOF
        
        self.directorio[nombre] = {
            "tamanio": tamanio_bytes,
            "cluster_inicio": asignados[0],
            "clusters": asignados,
            "fecha": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        
        print(f"  ✓ '{nombre}' ({tamanio_bytes:,} bytes, {n} clústeres): "
              f"clusters {asignados}")
        return True
    
    def eliminar_archivo(self, nombre: str) -> bool:
        """Libera los clústeres de un archivo."""
        if nombre not in self.directorio:
            print(f"  ✗ '{nombre}' no existe")
            return False
        
        info = self.directorio[nombre]
        for cluster in info["clusters"]:
            self.fat[cluster] = self.FREE
        del self.directorio[nombre]
        print(f"  ✓ '{nombre}' eliminado, {len(info['clusters'])} clústeres liberados")
        return True
    
    def calcular_fragmentacion(self) -> Dict:
        """Analiza la fragmentación del disco."""
        total = self.n_clusteres - 2  # sin los reservados
        usados = sum(1 for v in self.fat[2:] if v != self.FREE)
        libres = total - usados
        
        # Contar huecos libres (bloques contiguos)
        huecos = []
        en_hueco = False
        tamanio_hueco = 0
        for i in range(2, self.n_clusteres):
            if self.fat[i] == self.FREE:
                en_hueco = True
                tamanio_hueco += 1
            else:
                if en_hueco:
                    huecos.append(tamanio_hueco)
                    tamanio_hueco = 0
                    en_hueco = False
        if en_hueco:
            huecos.append(tamanio_hueco)
        
        return {
            "total_clusters": total,
            "usados": usados,
            "libres": libres,
            "porcentaje_uso": usados / total * 100,
            "huecos_libres": len(huecos),
            "mayor_hueco_libre": max(huecos) if huecos else 0
        }
    
    def imprimir_fat(self):
        """Muestra la FAT de forma visual."""
        print(f"\n  FAT ({self.n_clusteres} entradas, {self.bytes_por_cluster/1024:.0f}KB por clúster):")
        linea = "  "
        for i, v in enumerate(self.fat):
            if v == self.FREE:
                celda = f"[{i:2}:FREE]"
            elif v == self.EOF:
                celda = f"[{i:2}:EOF ]"
            elif v < 0:
                celda = f"[{i:2}:RSV ]"
            else:
                celda = f"[{i:2}:→{v:2} ]"
            linea += celda
            if (i + 1) % 6 == 0:
                print(linea)
                linea = "  "
        if linea.strip():
            print(linea)
    
    def imprimir_directorio(self):
        """Muestra el directorio raíz."""
        print(f"\n  Directorio raíz:")
        print(f"  {'Nombre':<20} {'Tamaño':>10} {'Clústeres':<30} {'Fecha'}")
        print(f"  {'-'*75}")
        for nombre, info in self.directorio.items():
            print(f"  {nombre:<20} {info['tamanio']:>10,} {str(info['clusters']):<30} {info['fecha']}")
        
        frag = self.calcular_fragmentacion()
        print(f"\n  Uso del disco: {frag['usados']}/{frag['total_clusters']} clústeres "
              f"({frag['porcentaje_uso']:.1f}%)")
        print(f"  Espacio libre: {frag['libres']} clústeres")
        print(f"  Huecos libres: {frag['huecos_libres']} "
              f"(mayor hueco: {frag['mayor_hueco_libre']} clústeres)")


# ==============================================================
# DEMO
# ==============================================================

def demo_gestion_archivos():
    print("=" * 60)
    print("  PARTE 1: GESTIÓN REAL DE ARCHIVOS")
    print("=" * 60)
    
    gestor = GestorArchivos()
    
    # Crear estructura de directorios
    gestor.crear_directorio("documentos")
    gestor.crear_directorio("programas")
    
    # Crear archivos
    gestor.crear_archivo("documentos/tarea1.txt", "Contenido de la tarea 1\nSistemas Operativos\n")
    gestor.crear_archivo("documentos/notas.txt", "Notas del parcial:\n- Procesos\n- Memoria\n")
    gestor.crear_archivo("programas/hello.py", 'print("Hola desde el SO!")\n')
    
    # Listar
    gestor.listar()
    
    # Metadata
    meta = gestor.obtener_metadata("documentos/tarea1.txt")
    print(f"\n  Metadata de tarea1.txt:")
    for k, v in meta.items():
        print(f"    {k}: {v}")
    
    # Copiar
    gestor.copiar("documentos/tarea1.txt", "documentos/tarea1_backup.txt")
    
    # Buscar
    encontrados = gestor.buscar("*.txt")
    print(f"\n  Búsqueda '*.txt': {encontrados}")
    
    gestor.limpiar()


def demo_fat():
    print("\n" + "=" * 60)
    print("  PARTE 2: SIMULADOR FAT")
    print("=" * 60)
    
    # FAT con 20 clústeres de 4KB cada uno
    fat = SimuladorFAT(n_clusteres=20, bytes_por_cluster=4096)
    
    print("\n  Creando archivos...")
    fat.crear_archivo("sistema.dll",   tamanio_bytes=5_000)   # 2 clústeres
    fat.crear_archivo("notas.txt",     tamanio_bytes=1_500)   # 1 clúster
    fat.crear_archivo("foto.jpg",      tamanio_bytes=15_000)  # 4 clústeres
    fat.crear_archivo("programa.exe",  tamanio_bytes=8_000)   # 2 clústeres
    
    fat.imprimir_fat()
    fat.imprimir_directorio()
    
    print("\n  Eliminando 'notas.txt' y 'sistema.dll'...")
    fat.eliminar_archivo("notas.txt")
    fat.eliminar_archivo("sistema.dll")
    
    print("\n  Intentando crear archivo grande (verá fragmentación)...")
    fat.crear_archivo("video.mp4", tamanio_bytes=12_000)  # 3 clústeres en huecos
    
    fat.imprimir_fat()
    fat.imprimir_directorio()


if __name__ == "__main__":
    print("\n" + "🖥️ " * 20)
    print("  PRÁCTICA: SISTEMA DE ARCHIVOS")
    print("  Unidad 6 — Sistemas Operativos")
    print("🖥️ " * 20)
    
    demo_gestion_archivos()
    demo_fat()
