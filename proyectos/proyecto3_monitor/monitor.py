# proyectos/proyecto3_monitor/monitor.py
# Proyecto 3: Monitor del Sistema Operativo en Tiempo Real
# =========================================================
# Este archivo es el STARTER CODE del Proyecto 3.
# Los estudiantes deben completarlo y agregar funcionalidades.

import os
import platform
import shutil
import time
import datetime
import subprocess


def limpiar_pantalla():
    """Limpia la consola."""
    os.system("cls" if platform.system() == "Windows" else "clear")


def barra_progreso(porcentaje: float, ancho: int = 30) -> str:
    """Genera una barra de progreso visual."""
    llenas = int(porcentaje / 100 * ancho)
    vacias = ancho - llenas
    return f"[{'█' * llenas}{'░' * vacias}] {porcentaje:.1f}%"


def obtener_info_disco() -> dict:
    """Obtiene información del disco principal."""
    ruta = "C:\\" if platform.system() == "Windows" else "/"
    total, usado, libre = shutil.disk_usage(ruta)
    gb = 1024 ** 3
    return {
        "ruta": ruta,
        "total_gb": total / gb,
        "usado_gb": usado / gb,
        "libre_gb": libre / gb,
        "porcentaje": (usado / total) * 100
    }


def obtener_info_sistema() -> dict:
    """Obtiene información general del sistema."""
    return {
        "so": f"{platform.system()} {platform.release()}",
        "equipo": platform.node(),
        "arquitectura": platform.machine(),
        "python": platform.python_version(),
        "usuario": os.getenv("USERNAME") or os.getenv("USER") or "desconocido",
    }


def obtener_info_directorio(ruta: str = None) -> dict:
    """Obtiene estadísticas del directorio actual."""
    if ruta is None:
        ruta = os.getcwd()
    try:
        entradas = os.listdir(ruta)
        archivos = sum(1 for e in entradas if os.path.isfile(os.path.join(ruta, e)))
        dirs = sum(1 for e in entradas if os.path.isdir(os.path.join(ruta, e)))
        return {"ruta": ruta, "archivos": archivos, "subdirectorios": dirs}
    except Exception:
        return {"ruta": ruta, "archivos": 0, "subdirectorios": 0}


def mostrar_monitor():
    """Muestra el panel de monitoreo del sistema."""
    ancho = 62
    borde_h = "═" * ancho
    
    sistema = obtener_info_sistema()
    disco = obtener_info_disco()
    directorio = obtener_info_directorio()
    ahora = datetime.datetime.now().strftime("%H:%M:%S")
    fecha = datetime.datetime.now().strftime("%d/%m/%Y")
    
    print(f"╔{borde_h}╗")
    print(f"║{'🖥️  MONITOR DEL SISTEMA — ' + ahora:^{ancho}}║")
    print(f"║{'Fecha: ' + fecha:^{ancho}}║")
    print(f"╠{borde_h}╣")
    
    # Info del SO
    linea_so = f"  SO: {sistema['so']} | {sistema['arquitectura']}"
    print(f"║{linea_so:<{ancho}}║")
    linea_eq = f"  Equipo: {sistema['equipo']} | Usuario: {sistema['usuario']}"
    print(f"║{linea_eq:<{ancho}}║")
    print(f"╠{borde_h}╣")
    
    # Disco
    print(f"║{'  DISCO:':<{ancho}}║")
    linea_d = (f"  {disco['ruta']}  "
               f"Total:{disco['total_gb']:.0f}GB  "
               f"Usado:{disco['usado_gb']:.0f}GB  "
               f"Libre:{disco['libre_gb']:.0f}GB")
    print(f"║{linea_d:<{ancho}}║")
    barra = "  " + barra_progreso(disco["porcentaje"], 28)
    print(f"║{barra:<{ancho}}║")
    print(f"╠{borde_h}╣")
    
    # Directorio
    print(f"║{'  DIRECTORIO ACTUAL:':<{ancho}}║")
    ruta_corta = directorio["ruta"]
    if len(ruta_corta) > ancho - 4:
        ruta_corta = "..." + ruta_corta[-(ancho - 7):]
    print(f"║  {ruta_corta:<{ancho-2}}║")
    linea_dir = f"  Archivos: {directorio['archivos']} | Subdirectorios: {directorio['subdirectorios']}"
    print(f"║{linea_dir:<{ancho}}║")
    print(f"╠{borde_h}╣")
    
    # Variables de entorno
    print(f"║{'  VARIABLES DE ENTORNO (primeras 5):':<{ancho}}║")
    vars_importantes = ["PATH", "USERNAME", "USER", "HOME", "COMPUTERNAME", "SHELL"]
    mostradas = 0
    for var in vars_importantes:
        val = os.environ.get(var, "")
        if val and mostradas < 5:
            linea_v = f"  {var} = {val[:45]}"
            if len(val) > 45:
                linea_v += "..."
            print(f"║{linea_v:<{ancho}}║")
            mostradas += 1
    print(f"╠{borde_h}╣")
    print(f"║{'  [R] Refrescar  [Q] Salir':^{ancho}}║")
    print(f"╚{borde_h}╝")


def modo_interactivo():
    """Ejecuta el monitor en modo interactivo, actualizando cada 3 segundos."""
    print("  Monitor iniciado. Presiona Ctrl+C para salir.")
    time.sleep(1)
    
    try:
        while True:
            limpiar_pantalla()
            mostrar_monitor()
            time.sleep(3)
    except KeyboardInterrupt:
        print("\n\n  Monitor detenido. ¡Hasta luego!")


def modo_demo():
    """Muestra el monitor una sola vez (para demostración)."""
    mostrar_monitor()
    print("\n  [MODO DEMO] El monitor interactivo se actualiza cada 3 segundos.")
    print("  Ejecuta sin --demo para el modo completo.")


if __name__ == "__main__":
    import sys
    print("\n" + "🖥️ " * 20)
    print("  PROYECTO 3: MONITOR DEL SISTEMA OPERATIVO")
    print("  Sistemas Operativos — Ing. Msc. Juan Carlos Peinado Pereira")
    print("🖥️ " * 20 + "\n")
    
    if "--demo" in sys.argv:
        modo_demo()
    else:
        modo_interactivo()
