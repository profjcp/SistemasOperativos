# Unidad 7 · Sistema Operativo MS-DOS y Línea de Comandos

## 🎯 Objetivo

Dominar los comandos fundamentales de línea de comandos (MS-DOS y bash/cmd modernos) como herramienta profesional para la administración de sistemas.

---

## Estructuras del MS-DOS

MS-DOS (Microsoft Disk Operating System) fue el SO predominante en PCs de los años 80-90. Su legado vive en el `cmd.exe` de Windows y las shells de Linux.

```
Estructura de MS-DOS:
┌──────────────────────────┐
│  Programas del usuario   │  ← tus .exe y .bat
├──────────────────────────┤
│  COMMAND.COM             │  ← intérprete de comandos (shell)
├──────────────────────────┤
│  MS-DOS (MSDOS.SYS)      │  ← servicios del SO
├──────────────────────────┤
│  BIOS                    │  ← hardware
└──────────────────────────┘
```

---

## Fundamentos y Órdenes Internas vs Externas

### Órdenes Internas

Incorporadas dentro del intérprete (`COMMAND.COM` / `cmd.exe`). No necesitan un archivo `.exe` externo.

| Comando | Descripción | Windows | Linux |
|---------|-------------|---------|-------|
| `dir` | Listar archivos | `dir` | `ls -la` |
| `cd` | Cambiar directorio | `cd carpeta` | `cd carpeta` |
| `md`/`mkdir` | Crear directorio | `md nueva` | `mkdir nueva` |
| `rd`/`rmdir` | Eliminar directorio | `rd vacia` | `rmdir vacia` |
| `copy` | Copiar archivo | `copy a b` | `cp a b` |
| `del` | Eliminar archivo | `del arch.txt` | `rm arch.txt` |
| `ren` | Renombrar | `ren a.txt b.txt` | `mv a.txt b.txt` |
| `type` | Mostrar contenido | `type arch.txt` | `cat arch.txt` |
| `cls` | Limpiar pantalla | `cls` | `clear` |
| `echo` | Imprimir texto | `echo Hola` | `echo Hola` |
| `set` | Variables de entorno | `set VAR=valor` | `export VAR=valor` |
| `path` | Ver/cambiar PATH | `path` | `echo $PATH` |
| `exit` | Salir de la shell | `exit` | `exit` |

### Órdenes Externas

Programas independientes en disco:

| Comando | Descripción |
|---------|-------------|
| `format` | Formatear un disco |
| `chkdsk` | Verificar errores en disco |
| `xcopy` | Copiar árbol de directorios |
| `attrib` | Cambiar atributos de archivos |
| `find` | Buscar texto en archivos |
| `sort` | Ordenar líneas |
| `more` | Paginar salida |
| `ipconfig` | Configuración de red (Windows) |
| `ping` | Verificar conectividad |

---

## Partes de un Comando

```
COMANDO  [opciones/modificadores]  [argumentos]

Ejemplo:
  dir      /a:h                    C:\Windows
  ───      ────                    ──────────
  comando  opción (mostrar ocultos) argumento (dónde)

xcopy  C:\origen  D:\destino  /s /e /h
─────  ─────────  ──────────  ───────
cmd    arg 1      arg 2       opciones múltiples
```

---

## Gestión de Archivos y Directorios

### Rutas absolutas vs relativas

```
Ruta absoluta: comienza desde la raíz
  C:\Usuarios\Juan\Documentos\tarea.txt  (Windows)
  /home/juan/documentos/tarea.txt        (Linux)

Ruta relativa: desde el directorio actual
  Documentos\tarea.txt   (Windows)
  documentos/tarea.txt   (Linux)
  .\subdir\archivo.txt   (. = directorio actual)
  ..\padre\archivo.txt   (.. = directorio padre)
```

---

## Programas por Lotes (Batch / Shell Scripts)

Un **archivo batch** (`.bat` en DOS/Windows, `.sh` en Linux) es un script con secuencia de comandos.

### Ejemplo: script de respaldo automático

```batch
@echo off
REM Backup automático — practica.bat

SET ORIGEN=C:\MisArchivos
SET DESTINO=D:\Backup

echo Iniciando respaldo...
echo Fecha: %DATE%

if not exist %DESTINO% (
    mkdir %DESTINO%
    echo Carpeta de destino creada.
)

xcopy %ORIGEN% %DESTINO% /s /e /y

echo Respaldo completado.
pause
```

### Estructuras de control en batch

```batch
REM Condicional
if exist archivo.txt (
    echo El archivo existe
) else (
    echo No existe
)

REM Bucle (FOR)
for %%f in (*.txt) do (
    echo Procesando: %%f
)

REM Variables
set NOMBRE=Juan
echo Hola %NOMBRE%
```

---

## 📁 Archivos de esta unidad

| Archivo | Descripción |
|---------|-------------|
| [`practica/01_comandos_shell.py`](./practica/01_comandos_shell.py) | Ejecutar comandos del SO desde Python |
| [`practica/backup.bat`](./practica/backup.bat) | Script de respaldo para Windows |
| [`practica/backup.sh`](./practica/backup.sh) | Script de respaldo para Linux |
| [`practica/enunciados.md`](./practica/enunciados.md) | Ejercicios de comandos |
