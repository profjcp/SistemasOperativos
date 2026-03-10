# Unidad 1 · Vista Previa de un Sistema Operativo

## 🎯 Objetivo

Conocer el entorno de trabajo de un sistema operativo moderno, instalarlo y configurarlo en un ambiente de máquina virtual, y explorar sus componentes fundamentales.

---

## 1.1 Ambiente del Sistema Operativo: Windows XP

Windows XP fue uno de los sistemas operativos más exitosos de Microsoft. Aunque ya no recibe soporte oficial, su arquitectura sirve como modelo de referencia para entender los SO modernos.

### Componentes visuales del entorno

```
┌─────────────────────────────────────────────────────────────────┐
│  Barra de título                          [_][□][X]             │
├─────────────────────────────────────────────────────────────────┤
│  Menú: Archivo  Edición  Ver  Herramientas  Ayuda               │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│              ÁREA DE TRABAJO (ESCRITORIO)                        │
│                                                                  │
│   🖥️ Mi PC        🌐 Internet       📁 Mis Documentos           │
│                                                                  │
│   📂 Papelera                                                    │
│                                                                  │
├─────────────────────────────────────────────────────────────────┤
│ [Inicio] [🖥️ Mi PC] [📁 Docs]          🔊 📶 12:30 PM          │
│  Barra de tareas                              Bandeja del sistema│
└─────────────────────────────────────────────────────────────────┘
```

### Elementos clave del entorno

| Elemento | Función |
|----------|---------|
| **Escritorio** | Espacio de trabajo principal |
| **Barra de tareas** | Lista de programas abiertos |
| **Botón Inicio** | Acceso a programas, configuración, apagado |
| **Panel de Control** | Configuración del sistema |
| **Explorador de Windows** | Gestión de archivos y carpetas |
| **Bandeja del sistema** | Programas en segundo plano, hora, volumen |

---

## 1.2 Instalación de la Máquina Virtual

Una **máquina virtual (VM)** permite ejecutar un sistema operativo dentro de otro. Es como tener una computadora simulada dentro de tu computadora real.

### ¿Por qué usar máquinas virtuales?

```
Tu computadora (Host)
┌─────────────────────────────────────────┐
│  Sistema Operativo Host (Windows 11)    │
│  ┌────────────────────────────────┐     │
│  │  VirtualBox / VMware           │     │
│  │  ┌──────────────────────────┐  │     │
│  │  │  SO Invitado (Windows XP)│  │     │
│  │  │  (máquina virtual)       │  │     │
│  │  └──────────────────────────┘  │     │
│  └────────────────────────────────┘     │
└─────────────────────────────────────────┘
```

### Software recomendado

- **VirtualBox** (gratuito): https://www.virtualbox.org
- **VMware Workstation Player** (gratuito para uso personal)

### Pasos generales para crear una VM

```
1. Descargar e instalar VirtualBox
2. Hacer clic en "Nueva"
3. Configurar:
   - Nombre: "Windows-XP-Lab"
   - Tipo: Microsoft Windows
   - Versión: Windows XP (32-bit)
   - RAM: 512 MB mínimo
   - Disco duro: 10 GB (dinámico)
4. Iniciar la VM e insertar la ISO del SO
5. Seguir el asistente de instalación
```

---

## 1.3 Instalación de Windows XP

### Fases del proceso de instalación

```
Fase 1: Pre-instalación
   → BIOS/UEFI detecta el medio de instalación
   → Se carga el gestor de arranque
   → Se inicia el asistente de instalación

Fase 2: Particionado y formato
   → Se elige la partición de destino
   → Se formatea (FAT32 o NTFS)
   → Se copian archivos del sistema

Fase 3: Configuración inicial
   → Nombre del equipo
   → Clave de producto
   → Zona horaria, idioma
   → Configuración de red
   → Creación de usuarios

Fase 4: Primer inicio
   → Detección de hardware
   → Activación de Windows
   → Listo para usar
```

---

## 1.4 Configuración del Sistema Operativo Windows XP

### Configuraciones esenciales

```
Panel de Control
├── Sistema            → Nombre del equipo, rendimiento
├── Red                → Configuración TCP/IP
├── Usuarios           → Crear/eliminar cuentas
├── Pantalla           → Resolución, fondo de escritorio
├── Agregar Hardware   → Drivers de dispositivos
└── Opciones de carpeta→ Mostrar archivos ocultos
```

### Configurar red TCP/IP manualmente

```
Panel de Control → Conexiones de Red → Área Local
→ Propiedades → TCP/IP → Propiedades
  ┌─────────────────────────────────┐
  │ Dirección IP:    192.168.1.10   │
  │ Máscara:         255.255.255.0  │
  │ Puerta de enlace: 192.168.1.1   │
  │ DNS primario:    8.8.8.8        │
  └─────────────────────────────────┘
```

---

## 1.5 Puesta en Marcha del Sistema Operativo

### Secuencia de arranque (Boot)

```
1. ENCENDER el equipo
        ↓
2. POST (Power-On Self Test)
   → La BIOS verifica hardware
        ↓
3. BIOS busca dispositivo de arranque
   (disco duro, USB, CD)
        ↓
4. MBR (Master Boot Record)
   → Carga el gestor de arranque
        ↓
5. Carga del Kernel del SO
   → Se inicializa el núcleo
        ↓
6. Inicio de servicios y controladores
        ↓
7. Pantalla de inicio de sesión (Login)
        ↓
8. Escritorio listo para el usuario
```

---

## 1.6 Sistemas de Archivos, Usuarios, Permisos, Grupos, Shell y Comandos

### Sistemas de archivos en Windows XP

| Sistema | Descripción | Tamaño máx. archivo |
|---------|-------------|---------------------|
| **FAT32** | Compatible, sin seguridad | 4 GB |
| **NTFS** | Seguridad, permisos, cifrado | 16 TB |

### Tipos de usuarios

```
Administrador (Administrator)
    ↓ máximos permisos
Usuario estándar (Power User)
    ↓ permisos limitados
Usuario invitado (Guest)
    ↓ mínimos permisos
```

### Permisos NTFS básicos

| Permiso | Descripción |
|---------|-------------|
| **Lectura** | Ver contenido del archivo/carpeta |
| **Escritura** | Modificar o crear archivos |
| **Ejecución** | Ejecutar programas |
| **Control total** | Todos los permisos anteriores |

### Shell y comandos básicos

La **Shell** (o intérprete de comandos) permite interactuar con el SO mediante texto.

En Windows XP: `cmd.exe`

```batch
:: Comandos básicos CMD de Windows XP
dir              :: listar archivos (= ls en Linux)
cd carpeta       :: cambiar directorio
md nueva         :: crear directorio (= mkdir)
copy a.txt b.txt :: copiar archivo
del archivo.txt  :: eliminar archivo
type archivo.txt :: mostrar contenido
ipconfig         :: mostrar configuración de red
ping 8.8.8.8     :: verificar conectividad
tasklist         :: listar procesos activos
```

---

## 📁 Archivos de esta unidad

| Archivo | Descripción |
|---------|-------------|
| [`practica/01_explorar_sistema.py`](./practica/01_explorar_sistema.py) | Explorar el SO con Python |
| [`practica/02_gestion_usuarios.py`](./practica/02_gestion_usuarios.py) | Simular gestión de usuarios y permisos |
| [`practica/enunciados.md`](./practica/enunciados.md) | Ejercicios prácticos |
