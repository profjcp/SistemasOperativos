# Unidad 1 - Vista previa de un sistema operativo actual

## Objetivo

Reconocer el entorno de trabajo de sistemas operativos actuales, preparar un laboratorio virtual y explorar componentes basicos de administracion del sistema.

## 1.1 Ambiente del sistema operativo actual

Esta unidad se enfoca en plataformas vigentes: Windows 11, Linux de escritorio y macOS.

### Componentes comunes del entorno grafico

| Elemento | Funcion |
|----------|---------|
| Escritorio | Espacio principal de trabajo |
| Barra/Dock | Acceso a aplicaciones activas y fijadas |
| Menu del sistema | Configuracion, energia, red y usuarios |
| Explorador/Finder | Gestion de archivos y carpetas |
| Centro de notificaciones | Alertas del sistema y aplicaciones |

## 1.2 Laboratorio con maquina virtual

Una maquina virtual permite practicar configuracion, red y comandos sin comprometer el sistema anfitrion.

### Herramientas recomendadas

- VirtualBox
- VMware Workstation Player o VMware Fusion
- UTM (alternativa ligera en macOS)

### Guia rapida de creacion

```text
1. Crear una nueva VM
2. Seleccionar una ISO actual (Windows 11 o Linux)
3. Asignar recursos sugeridos:
   - RAM: 4 GB o mas
   - CPU: 2 nucleos o mas
   - Disco: 40 GB dinamico
4. Configurar red en NAT o puente
5. Instalar el SO y crear usuario de laboratorio
```

## 1.3 Instalacion y configuracion inicial

### Fases de instalacion

```text
Fase 1: Arranque desde medio de instalacion
Fase 2: Seleccion de disco y sistema de archivos
Fase 3: Configuracion regional y cuentas
Fase 4: Actualizaciones y controladores
Fase 5: Validacion de red y herramientas basicas
```

### Configuraciones base recomendadas

1. Nombre del equipo y usuario administrador local
2. Red y DNS
3. Politicas de actualizacion automatica
4. Configuracion de firewall y privacidad
5. Carpeta de trabajo del curso

## 1.4 Secuencia de arranque

```text
1. Encendido
2. POST/firmware (UEFI)
3. Gestor de arranque
4. Carga del kernel
5. Inicializacion de servicios
6. Inicio de sesion
7. Entorno de usuario listo
```

## 1.5 Usuarios, permisos, archivos y shell

### Sistemas de archivos de referencia

| Plataforma | Sistema principal | Nota |
|------------|-------------------|------|
| Windows 11 | NTFS/ReFS | Permisos ACL y journaling |
| Linux | ext4/xfs/btrfs | Permisos POSIX y enlaces |
| macOS | APFS | Snapshots y cifrado integrado |

### Tipos de cuenta

- Administrador
- Usuario estandar
- Invitado o cuenta restringida

### Shells actuales

| Plataforma | Shell frecuente |
|------------|------------------|
| Windows | PowerShell, CMD |
| Linux | Bash, Zsh |
| macOS | Zsh |

### Comandos base equivalentes

| Tarea | Windows | Linux/macOS |
|------|---------|-------------|
| Listar archivos | `dir` | `ls -la` |
| Cambiar directorio | `cd` | `cd` |
| Crear carpeta | `mkdir nombre` | `mkdir nombre` |
| Copiar archivo | `copy a b` | `cp a b` |
| Eliminar archivo | `del a.txt` | `rm a.txt` |
| Mostrar red | `ipconfig` | `ip a` o `ifconfig` |

## Fundamentos teoricos

1. Arquitectura basica de un SO (kernel, servicios, interfaz)
2. Diferencia entre sistema anfitrion e invitado
3. Relacion entre usuarios, permisos y seguridad

## Ejercicios sugeridos

1. Identificar componentes del entorno en el SO del estudiante
2. Crear y configurar una VM funcional
3. Comparar 10 comandos entre Windows y Linux/macOS

## Rubrica de la unidad

| Criterio | 5 | 3 | 1 |
|----------|---|---|---|
| Comprension conceptual | Explica con precision y ejemplos | Explica parcialmente | Muestra confusiones fuertes |
| Practica en laboratorio | VM operativa y bien configurada | VM con configuracion minima | VM no funcional |
| Evidencia tecnica | Capturas, comandos y analisis completo | Evidencia parcial | Sin evidencia verificable |

## Evidencia de mini-proyecto

Entregar una ficha tecnica del entorno de laboratorio (host + VM) con:

1. Recursos asignados
2. Configuracion de red
3. Usuario y permisos iniciales
4. Lista corta de comandos probados

## Archivos de esta unidad

| Archivo | Descripcion |
|---------|-------------|
| [practica/01_explorar_sistema.py](./practica/01_explorar_sistema.py) | Exploracion del sistema operativo desde Python |
