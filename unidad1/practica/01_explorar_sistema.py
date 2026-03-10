# practica/01_explorar_sistema.py
# Unidad 1: Explorar el Sistema Operativo con Python
# ====================================================
# Python puede consultarle al SO información sobre sí mismo.
# Este script muestra cómo obtener datos reales del sistema.

import os
import platform
import sys
import shutil
import datetime


def separador(titulo: str) -> None:
    """Imprime un separador con título."""
    print(f"\n{'='*55}")
    print(f"  {titulo}")
    print('='*55)


def info_sistema_operativo() -> None:
    """Muestra información general del sistema operativo."""
    separador("1. INFORMACIÓN DEL SISTEMA OPERATIVO")
    
    print(f"  Sistema operativo : {platform.system()}")
    print(f"  Versión           : {platform.version()}")
    print(f"  Arquitectura      : {platform.machine()}")
    print(f"  Procesador        : {platform.processor()}")
    print(f"  Nombre del equipo : {platform.node()}")
    print(f"  Release           : {platform.release()}")
    print(f"  Python versión    : {sys.version.split()[0]}")
    print(f"  Fecha y hora      : {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")


def info_directorios() -> None:
    """Muestra información sobre el sistema de archivos."""
    separador("2. DIRECTORIOS DEL SISTEMA")
    
    # Directorio actual
    directorio_actual = os.getcwd()
    print(f"  Directorio actual : {directorio_actual}")
    
    # Directorio del usuario
    directorio_home = os.path.expanduser("~")
    print(f"  Directorio home   : {directorio_home}")
    
    # Variable PATH
    rutas_path = os.environ.get("PATH", "").split(os.pathsep)
    print(f"\n  Rutas en PATH ({len(rutas_path)} entradas):")
    for ruta in rutas_path[:5]:  # mostrar solo las primeras 5
        print(f"    → {ruta}")
    if len(rutas_path) > 5:
        print(f"    ... y {len(rutas_path) - 5} más")


def info_disco() -> None:
    """Muestra información sobre el espacio en disco."""
    separador("3. ESPACIO EN DISCO")
    
    # Disco donde está el SO
    total, usado, libre = shutil.disk_usage("/")
    gb = 1024 ** 3
    
    print(f"  Partición principal (/):")
    print(f"    Total  : {total / gb:.1f} GB")
    print(f"    Usado  : {usado / gb:.1f} GB")
    print(f"    Libre  : {libre / gb:.1f} GB")
    
    # Barra visual de uso
    porcentaje = (usado / total) * 100
    barras_llenas = int(porcentaje / 5)
    barra = "█" * barras_llenas + "░" * (20 - barras_llenas)
    print(f"    Uso    : [{barra}] {porcentaje:.1f}%")


def info_variables_entorno() -> None:
    """Muestra variables de entorno del sistema."""
    separador("4. VARIABLES DE ENTORNO (primeras 10)")
    
    variables = dict(os.environ)
    claves_interes = [
        "OS", "COMPUTERNAME", "USERNAME", "USERPROFILE",
        "HOME", "SHELL", "TERM", "LANG", "LOGNAME", "USER"
    ]
    
    mostradas = 0
    # Primero mostrar las de interés
    for clave in claves_interes:
        if clave in variables:
            valor = variables[clave]
            if len(valor) > 50:
                valor = valor[:47] + "..."
            print(f"  {clave:<20} = {valor}")
            mostradas += 1
    
    # Completar con otras si hay espacio
    for clave, valor in variables.items():
        if mostradas >= 10:
            break
        if clave not in claves_interes:
            if len(valor) > 50:
                valor = valor[:47] + "..."
            print(f"  {clave:<20} = {valor}")
            mostradas += 1


def explorar_directorio(ruta: str, niveles: int = 2) -> None:
    """
    Muestra la estructura de un directorio en forma de árbol.
    
    Args:
        ruta: Ruta del directorio a explorar.
        niveles: Profundidad máxima de exploración.
    """
    separador(f"5. ESTRUCTURA DEL DIRECTORIO: {ruta}")
    
    def _imprimir_arbol(directorio: str, nivel: int, prefijo: str = "") -> None:
        if nivel > niveles:
            return
        try:
            entradas = sorted(os.listdir(directorio))
        except PermissionError:
            print(f"{prefijo}  [Sin permiso de acceso]")
            return
        
        entradas = entradas[:10]  # limitar a 10 por directorio
        
        for i, entrada in enumerate(entradas):
            es_ultimo = i == len(entradas) - 1
            conector = "└── " if es_ultimo else "├── "
            ruta_completa = os.path.join(directorio, entrada)
            
            if os.path.isdir(ruta_completa):
                print(f"{prefijo}{conector}📁 {entrada}/")
                extensión = "    " if es_ultimo else "│   "
                _imprimir_arbol(ruta_completa, nivel + 1, prefijo + extensión)
            else:
                tamanio = os.path.getsize(ruta_completa)
                print(f"{prefijo}{conector}📄 {entrada} ({tamanio:,} bytes)")
    
    print(f"  📂 {ruta}")
    _imprimir_arbol(ruta, 1, "  ")


def simular_permisos() -> None:
    """
    Simula el sistema de permisos UNIX/Linux (rwxrwxrwx).
    Muestra cómo interpretar los permisos de archivos.
    """
    separador("6. SISTEMA DE PERMISOS (simulación)")
    
    def interpretar_permiso(octal: str) -> str:
        """Convierte un número octal a string rwx."""
        bits = {'0': '---', '1': '--x', '2': '-w-', '3': '-wx',
                '4': 'r--', '5': 'r-x', '6': 'rw-', '7': 'rwx'}
        return "".join(bits.get(c, '?') for c in octal)
    
    ejemplos = [
        ("755", "Directorio típico"),
        ("644", "Archivo de texto típico"),
        ("777", "Todos los permisos (peligroso)"),
        ("600", "Solo el dueño puede leer/escribir"),
        ("755", "Archivo ejecutable"),
        ("000", "Sin permisos para nadie"),
    ]
    
    print(f"  {'Octal':<8} {'Dueño':<8} {'Grupo':<8} {'Otros':<8} {'Descripción'}")
    print(f"  {'-'*60}")
    
    for octal, desc in ejemplos:
        partes = interpretar_permiso(octal)
        d = partes[0:3]
        g = partes[3:6]
        o = partes[6:9]
        print(f"  {octal:<8} {d:<8} {g:<8} {o:<8} {desc}")
    
    print(f"\n  Cómo leer: r=leer, w=escribir, x=ejecutar, -=sin permiso")
    print(f"  Ejemplo: 644 → dueño puede leer/escribir, grupo/otros solo leer")
    
    # Mostrar permisos reales de archivos en el directorio actual
    print(f"\n  Permisos de archivos en el directorio actual:")
    try:
        for nombre in sorted(os.listdir("."))[:5]:
            stat = os.stat(nombre)
            modo = oct(stat.st_mode)[-3:]
            perms = interpretar_permiso(modo)
            tipo = "📁" if os.path.isdir(nombre) else "📄"
            print(f"    {tipo} {perms} ({modo})  {nombre}")
    except Exception as e:
        print(f"    No se pueden leer: {e}")


def main():
    print("\n" + "🖥️ " * 20)
    print("  EXPLORADOR DEL SISTEMA OPERATIVO")
    print("  Práctica 1 - Unidad 1 - Sistemas Operativos")
    print("🖥️ " * 20)
    
    info_sistema_operativo()
    info_directorios()
    info_disco()
    info_variables_entorno()
    explorar_directorio(os.path.expanduser("~"), niveles=1)
    simular_permisos()
    
    print(f"\n{'='*55}")
    print("  ✅ Exploración completada")
    print(f"{'='*55}\n")


if __name__ == "__main__":
    main()
