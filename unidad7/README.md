# Unidad 7 - Shell y linea de comandos en SO actuales

## Objetivo

Dominar comandos de shell y automatizacion basica en entornos actuales (PowerShell/CMD, Bash y Zsh) para tareas de administracion de sistemas.

## 7.1 Fundamento

La shell es la interfaz textual entre usuario y sistema operativo. Permite automatizar tareas repetitivas, inspeccionar el sistema y administrar archivos, procesos y red.

## 7.2 Comandos internos y externos

### Comandos internos

Se ejecutan dentro de la propia shell.

| Tarea | Windows (PowerShell/CMD) | Linux/macOS (Bash/Zsh) |
|------|---------------------------|------------------------|
| Listar archivos | `dir` o `Get-ChildItem` | `ls -la` |
| Cambiar directorio | `cd` | `cd` |
| Crear carpeta | `mkdir carpeta` | `mkdir carpeta` |
| Renombrar | `ren a b` o `Rename-Item` | `mv a b` |
| Mostrar contenido | `type archivo.txt` o `Get-Content` | `cat archivo.txt` |
| Limpiar pantalla | `cls` | `clear` |

### Comandos externos

Son ejecutables del sistema o herramientas instaladas.

| Comando | Uso |
|---------|-----|
| `ping` | Prueba de conectividad |
| `tracert`/`traceroute` | Ruta de red |
| `ipconfig`/`ip a` | Configuracion de interfaces |
| `findstr`/`grep` | Busqueda de texto |
| `sort` | Orden de lineas |

## 7.3 Estructura de un comando

```text
comando [opciones] [argumentos]

Ejemplo en Linux/macOS:
ls -la /home/usuario

Ejemplo en Windows:
Get-ChildItem -Force C:\Users
```

## 7.4 Rutas y navegacion

```text
Ruta absoluta:
  C:\Users\Ana\Documentos\tarea.txt
  /home/ana/documentos/tarea.txt

Ruta relativa:
  .\documentos\tarea.txt
  ./documentos/tarea.txt
```

## 7.5 Scripting basico

Un script permite ejecutar una secuencia de comandos de forma automatica.

### Ejemplo en Bash

```bash
#!/usr/bin/env bash
ORIGEN="$HOME/documentos"
DESTINO="$HOME/backup"

mkdir -p "$DESTINO"
cp -r "$ORIGEN" "$DESTINO"
echo "Respaldo finalizado"
```

### Ejemplo en PowerShell

```powershell
$origen = "$env:USERPROFILE\Documents"
$destino = "$env:USERPROFILE\Backup"

New-Item -ItemType Directory -Path $destino -Force | Out-Null
Copy-Item -Path $origen -Destination $destino -Recurse -Force
Write-Host "Respaldo finalizado"
```

## Ejercicios sugeridos

1. Ejecutar comandos equivalentes en Windows y Linux/macOS.
2. Crear un script de respaldo simple para una carpeta de trabajo.
3. Generar un reporte basico de red y procesos en texto plano.

## Rubrica de la unidad

| Criterio | 5 | 3 | 1 |
|----------|---|---|---|
| Uso de comandos | Selecciona comandos adecuados y explica banderas | Usa comandos con ayuda parcial | Uso incorrecto o incompleto |
| Automatizacion | Script funcional y reutilizable | Script funcional minimo | Script no funcional |
| Analisis | Interpreta salidas y propone mejoras | Describe salidas | Sin interpretacion |

## Mini-proyecto

Construir un script multiplataforma (o dos scripts equivalentes) que:

1. Cree carpeta de respaldo si no existe.
2. Copie archivos de una ruta origen.
3. Registre fecha y resultado de la ejecucion.

## Archivos de esta unidad

| Archivo | Descripcion |
|---------|-------------|
| [practica/01_comandos_shell.py](./practica/01_comandos_shell.py) | Ejecucion de comandos del sistema desde Python |
