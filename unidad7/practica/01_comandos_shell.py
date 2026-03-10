# practica/01_comandos_shell.py
# Unidad 7: Ejecutar comandos del SO desde Python + Shell interactiva
# ===================================================================
# Python puede ejecutar comandos del sistema operativo usando subprocess.
# Esto permite automatizar tareas de administración.

import subprocess
import os
import platform
import shutil
from typing import Tuple


SISTEMA = platform.system()  # 'Windows' o 'Linux' o 'Darwin'


def cmd(comando: str, descripcion: str = "") -> Tuple[str, str]:
    """
    Ejecuta un comando del sistema y retorna (stdout, stderr).
    
    Args:
        comando: Comando a ejecutar (string).
        descripcion: Descripción para mostrar al usuario.
    """
    if descripcion:
        print(f"\n  [CMD] {descripcion}")
        print(f"  > {comando}")
    
    resultado = subprocess.run(
        comando,
        shell=True,
        capture_output=True,
        text=True,
        timeout=10
    )
    
    if resultado.stdout:
        for linea in resultado.stdout.strip().split('\n')[:10]:  # max 10 líneas
            print(f"  {linea}")
    if resultado.stderr and resultado.returncode != 0:
        print(f"  [Error] {resultado.stderr.strip()[:200]}")
    
    return resultado.stdout, resultado.stderr


def detectar_so():
    """Detecta el sistema operativo y adapta los comandos."""
    if SISTEMA == "Windows":
        return {
            "listar":      "dir /b",
            "info_red":    "ipconfig",
            "procesos":    "tasklist | findstr /i python",
            "uso_disco":   "wmic logicaldisk get size,freespace,caption",
            "mem_info":    "wmic OS get TotalVisibleMemorySize,FreePhysicalMemory",
            "fecha":       "echo %DATE% %TIME%",
            "usuario":     "echo %USERNAME%",
            "ping":        "ping -n 2 8.8.8.8",
        }
    else:  # Linux / macOS
        return {
            "listar":      "ls -la",
            "info_red":    "ip addr show 2>/dev/null || ifconfig 2>/dev/null",
            "procesos":    "ps aux | grep python | head -5",
            "uso_disco":   "df -h",
            "mem_info":    "free -h 2>/dev/null || vm_stat 2>/dev/null",
            "fecha":       "date",
            "usuario":     "whoami",
            "ping":        "ping -c 2 8.8.8.8",
        }


class ShellInteractiva:
    """
    Mini shell interactiva que acepta comandos del usuario.
    
    Implementa los comandos más comunes de MS-DOS/Linux.
    Útil para practicar sin riesgo en el sistema real.
    """
    
    COMANDOS_HELP = """
  Comandos disponibles:
  ─────────────────────────────────────────────
  dir / ls              → Listar directorio actual
  cd <ruta>             → Cambiar directorio
  pwd                   → Mostrar directorio actual
  mkdir <nombre>        → Crear directorio
  rmdir <nombre>        → Eliminar directorio vacío
  type <archivo>        → Mostrar contenido de archivo
  copy <origen> <dest>  → Copiar archivo
  del <archivo>         → Eliminar archivo
  echo <texto>          → Mostrar texto
  cls / clear           → Limpiar pantalla
  set                   → Mostrar variables de entorno
  date                  → Mostrar fecha y hora
  whoami                → Usuario actual
  sysinfo               → Información del sistema
  ayuda / help          → Mostrar esta ayuda
  salir / exit          → Salir de la shell
  ─────────────────────────────────────────────
  También puedes ejecutar comandos del SO directamente.
    """
    
    def __init__(self):
        self.directorio_actual = os.getcwd()
        self.historial = []
        self.variables = dict(os.environ)
    
    def _prompt(self) -> str:
        if SISTEMA == "Windows":
            return f"{self.directorio_actual}> "
        else:
            return f"{os.path.basename(self.directorio_actual)}$ "
    
    def ejecutar(self, entrada: str) -> bool:
        """
        Procesa un comando. Retorna False para salir.
        """
        entrada = entrada.strip()
        if not entrada:
            return True
        
        self.historial.append(entrada)
        partes = entrada.split()
        cmd_principal = partes[0].lower()
        args = partes[1:] if len(partes) > 1 else []
        
        # Comandos internos implementados
        if cmd_principal in ("salir", "exit", "quit"):
            print("  ¡Hasta luego!")
            return False
        
        elif cmd_principal in ("ayuda", "help", "?"):
            print(self.COMANDOS_HELP)
        
        elif cmd_principal in ("cls", "clear"):
            os.system("cls" if SISTEMA == "Windows" else "clear")
        
        elif cmd_principal in ("dir", "ls"):
            self._listar(args[0] if args else ".")
        
        elif cmd_principal == "cd":
            self._cambiar_dir(args[0] if args else os.path.expanduser("~"))
        
        elif cmd_principal == "pwd":
            print(f"  {self.directorio_actual}")
        
        elif cmd_principal == "mkdir":
            if args:
                try:
                    os.makedirs(os.path.join(self.directorio_actual, args[0]))
                    print(f"  Directorio '{args[0]}' creado.")
                except FileExistsError:
                    print(f"  El directorio '{args[0]}' ya existe.")
            else:
                print("  Uso: mkdir <nombre>")
        
        elif cmd_principal in ("rmdir", "rd"):
            if args:
                try:
                    os.rmdir(os.path.join(self.directorio_actual, args[0]))
                    print(f"  Directorio '{args[0]}' eliminado.")
                except OSError as e:
                    print(f"  Error: {e}")
            else:
                print("  Uso: rmdir <nombre>")
        
        elif cmd_principal in ("type", "cat"):
            if args:
                self._mostrar_archivo(args[0])
            else:
                print("  Uso: type <archivo>")
        
        elif cmd_principal in ("copy", "cp"):
            if len(args) >= 2:
                try:
                    shutil.copy2(args[0], args[1])
                    print(f"  Copiado: {args[0]} → {args[1]}")
                except Exception as e:
                    print(f"  Error: {e}")
            else:
                print("  Uso: copy <origen> <destino>")
        
        elif cmd_principal in ("del", "rm"):
            if args:
                try:
                    os.remove(os.path.join(self.directorio_actual, args[0]))
                    print(f"  '{args[0]}' eliminado.")
                except Exception as e:
                    print(f"  Error: {e}")
            else:
                print("  Uso: del <archivo>")
        
        elif cmd_principal == "echo":
            texto = " ".join(args)
            # Sustituir variables %VAR% o $VAR
            for var, val in self.variables.items():
                texto = texto.replace(f"%{var}%", val).replace(f"${var}", val)
            print(f"  {texto}")
        
        elif cmd_principal == "set":
            if args:
                if "=" in args[0]:
                    k, v = args[0].split("=", 1)
                    self.variables[k] = v
                    print(f"  Variable establecida: {k}={v}")
                else:
                    val = self.variables.get(args[0], "No definida")
                    print(f"  {args[0]}={val}")
            else:
                for k, v in list(self.variables.items())[:10]:
                    print(f"  {k}={v[:50]}")
        
        elif cmd_principal in ("date", "fecha"):
            import datetime
            print(f"  {datetime.datetime.now().strftime('%A %d/%m/%Y %H:%M:%S')}")
        
        elif cmd_principal == "whoami":
            print(f"  {os.getenv('USERNAME') or os.getenv('USER') or 'desconocido'}")
        
        elif cmd_principal == "sysinfo":
            self._sysinfo()
        
        elif cmd_principal == "historial":
            for i, c in enumerate(self.historial[:-1], 1):
                print(f"  {i:3}  {c}")
        
        else:
            # Intentar ejecutar como comando del SO
            try:
                resultado = subprocess.run(
                    entrada, shell=True, capture_output=True,
                    text=True, cwd=self.directorio_actual, timeout=15
                )
                if resultado.stdout:
                    print(resultado.stdout[:1000])
                if resultado.stderr:
                    print(f"  Error: {resultado.stderr[:300]}")
            except subprocess.TimeoutExpired:
                print("  Tiempo de espera agotado.")
            except Exception as e:
                print(f"  Comando no reconocido: {e}")
        
        return True
    
    def _listar(self, ruta: str = "."):
        """Lista un directorio."""
        ruta_abs = os.path.join(self.directorio_actual, ruta)
        try:
            entradas = sorted(os.listdir(ruta_abs))
            print(f"\n  Listado de: {os.path.abspath(ruta_abs)}")
            print(f"  {'Tipo':<6} {'Nombre':<30} {'Tamaño':>12}")
            print(f"  {'-'*52}")
            for nombre in entradas:
                ruta_completa = os.path.join(ruta_abs, nombre)
                es_dir = os.path.isdir(ruta_completa)
                tamanio = "" if es_dir else f"{os.path.getsize(ruta_completa):,}"
                tipo = "<DIR>" if es_dir else "     "
                print(f"  {tipo:<6} {nombre:<30} {tamanio:>12}")
            print(f"\n  {len(entradas)} entradas")
        except PermissionError:
            print("  Acceso denegado.")
        except FileNotFoundError:
            print(f"  No se encontró: {ruta}")
    
    def _cambiar_dir(self, ruta: str):
        if ruta == "..":
            nuevo = os.path.dirname(self.directorio_actual)
        elif os.path.isabs(ruta):
            nuevo = ruta
        else:
            nuevo = os.path.join(self.directorio_actual, ruta)
        
        nuevo = os.path.normpath(nuevo)
        if os.path.isdir(nuevo):
            self.directorio_actual = nuevo
            print(f"  Directorio actual: {self.directorio_actual}")
        else:
            print(f"  No existe el directorio: {ruta}")
    
    def _mostrar_archivo(self, nombre: str):
        ruta = os.path.join(self.directorio_actual, nombre)
        try:
            with open(ruta, 'r', encoding='utf-8', errors='replace') as f:
                contenido = f.read()
            print(f"\n  --- {nombre} ---")
            for linea in contenido.split('\n')[:30]:
                print(f"  {linea}")
            if contenido.count('\n') > 30:
                print(f"  ... ({contenido.count(chr(10))} líneas totales)")
        except Exception as e:
            print(f"  Error al leer: {e}")
    
    def _sysinfo(self):
        print(f"\n  Sistema Operativo  : {platform.system()} {platform.release()}")
        print(f"  Arquitectura       : {platform.machine()}")
        print(f"  Nombre del equipo  : {platform.node()}")
        print(f"  Python             : {platform.python_version()}")
        print(f"  Directorio actual  : {self.directorio_actual}")
    
    def iniciar(self):
        """Inicia la shell interactiva."""
        print("\n" + "="*55)
        print("  MINI SHELL — Práctica de Comandos")
        print("  Unidad 7 — Sistemas Operativos")
        print("  Escribe 'ayuda' para ver los comandos disponibles.")
        print("  Escribe 'salir' para terminar.")
        print("="*55)
        
        while True:
            try:
                entrada = input(f"\n{self._prompt()}")
                if not self.ejecutar(entrada):
                    break
            except (KeyboardInterrupt, EOFError):
                print("\n  [Ctrl+C] Saliendo...")
                break


# ==============================================================
# DEMO NO INTERACTIVA (para ejecutar en CI/testing)
# ==============================================================

def demo_comandos():
    print("\n" + "🖥️ " * 20)
    print("  PRÁCTICA: COMANDOS DEL SISTEMA OPERATIVO")
    print("  Unidad 7 — Sistemas Operativos")
    print("🖥️ " * 20)
    
    comandos = detectar_so()
    
    print(f"\n  Sistema detectado: {SISTEMA}")
    
    cmd(comandos["fecha"],    "Fecha y hora del sistema")
    cmd(comandos["usuario"],  "Usuario actual")
    cmd(comandos["uso_disco"],"Uso del disco")
    cmd(comandos["listar"],   "Listado del directorio actual")


if __name__ == "__main__":
    import sys
    if "--demo" in sys.argv:
        demo_comandos()
    else:
        # Modo interactivo
        shell = ShellInteractiva()
        shell.iniciar()
