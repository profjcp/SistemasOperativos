# Unidad 6 · Sistema de Archivos

## 🎯 Objetivo

Comprender cómo el SO organiza y gestiona los datos en dispositivos de almacenamiento, incluyendo la estructura de archivos y directorios, métodos de acceso y fragmentación.

---

## 6.1 Archivos y Directorios

### ¿Qué es un archivo?

Un **archivo** es una unidad lógica de almacenamiento. Para el usuario es una colección de datos con nombre; para el SO es una secuencia de bytes en disco.

```
Atributos de un archivo:
┌────────────────────────────────────────┐
│ nombre       : "informe_final.pdf"     │
│ extensión    : .pdf                    │
│ tamaño       : 2.4 MB                  │
│ fecha creación: 2024-03-15 10:30       │
│ última modif.: 2024-03-20 14:45        │
│ permisos     : rwxr--r-- (744)         │
│ propietario  : juancarlos              │
│ ubicación    : cluster 1527 en disco   │
└────────────────────────────────────────┘
```

### Estructura de directorios

```
/ (raíz)
├── Windows/
│   ├── System32/
│   │   ├── kernel32.dll
│   │   └── ntdll.dll
│   └── notepad.exe
├── Usuarios/
│   └── JuanCarlos/
│       ├── Documentos/
│       │   └── tesis.docx
│       └── Descargas/
└── Archivos de Programa/
    └── Python/
        └── python.exe
```

---

## 6.2 Almacenamiento Físico de Datos

El disco duro divide su superficie en **sectores** (512 bytes o 4096 bytes) que se agrupan en **clústeres**.

```
Disco duro físico:
  Platos → Pistas → Sectores → Clústeres

  Un CLÚSTER = N sectores contiguos
  Un ARCHIVO puede ocupar varios clústeres
  La FAT o el MFT registra qué clústeres pertenecen a cada archivo
```

---

## 6.3 Asignación del Espacio de Almacenamiento

### Asignación contigua

El archivo ocupa bloques consecutivos en disco.

```
Disco: [A][A][A][B][B][C][C][C][C][ ][ ][ ]
       ←──────────────────────────────────▶
       A en bloques 0-2, B en 3-4, C en 5-8

Ventaja: Acceso rápido (sin saltos del cabezal)
Desventaja: Fragmentación externa, difícil crecer
```

### Asignación enlazada (como lista enlazada)

Cada bloque tiene un puntero al siguiente bloque del archivo.

```
Archivo "datos.txt":
  Bloque 2 ──▶ Bloque 7 ──▶ Bloque 14 ──▶ Bloque 3 ──▶ EOF
  [datos...]   [datos...]   [datos...]     [datos...]

FAT (File Allocation Table):
  Entrada 2  → 7     (siguiente bloque)
  Entrada 7  → 14
  Entrada 14 → 3
  Entrada 3  → EOF
```

### Asignación indexada (i-node en Linux)

Un bloque especial (i-node) contiene todos los punteros a los bloques del archivo.

```
i-node del archivo:
┌─────────────────┐
│ tamaño: 10 KB   │
│ bloques:        │
│   puntero 1: 5  │ ──▶ Bloque 5 [datos]
│   puntero 2: 12 │ ──▶ Bloque 12 [datos]
│   puntero 3: 27 │ ──▶ Bloque 27 [datos]
│   puntero 4: 3  │ ──▶ Bloque 3 [datos]
└─────────────────┘
```

---

## 6.4 Fragmentación

### 6.4.1 Fragmentación Interna

Ocurre cuando se asigna **más espacio del necesario**.

```
Clúster = 4 KB
Archivo = 5 bytes

Clúster 1: [5 bytes usados | 4091 bytes DESPERDICIADOS]
           └──────────────────────────────────────────┘
                    Fragmentación interna: 4091 bytes
```

### 6.4.2 Fragmentación Externa

Ocurre cuando hay espacio libre suficiente pero **no contiguo**.

```
[A][A][ ][ ][ ][B][B][B][ ][ ][C][ ][ ]
       └───────┘             └──────┘
        3 libres              2 libres = 5 libres total
        
Si quiero guardar un archivo de 4 bloques... ¡no cabe!
Aunque hay 5 bloques libres, ningún hueco tiene 4 contiguos.

Solución: Desfragmentación (compactar los datos)
```

---

## 6.5 Métodos de Acceso en los Sistemas de Archivos

| Método | Descripción | Ejemplo |
|--------|-------------|---------|
| **Acceso secuencial** | Leer/escribir de principio a fin, en orden | Cintas magnéticas, logs |
| **Acceso directo** | Saltar a cualquier posición (offset) | Bases de datos, disco |
| **Acceso indexado** | Usar un índice para encontrar datos rápidamente | Bases de datos relacionales |

---

## 6.6 Sistemas de Archivos Aislados

| Sistema | SO | Características |
|---------|-----|----------------|
| **FAT32** | Windows 9x | Simple, compatible, límite 4 GB por archivo |
| **NTFS** | Windows 10/11 | Permisos, cifrado, journaling, sin limite practico |
| **ext4** | Linux | Journaling, gran rendimiento, límite 16 TB |
| **HFS+** | macOS | Optimizado para Mac, case-insensitive |
| **exFAT** | Universal | Para USB/SD, sin límite de tamaño de archivo |

---

## 6.7 Sistemas de Archivos Compartidos o de Red

```
Protocolo SMB/CIFS (Windows):
  Computadora A ──── Red ──── Servidor de archivos
  (cliente)          ↕        (comparte carpetas)
                   SMB
  
Protocolo NFS (Linux/Unix):
  Linux Client ──── Red ──── NFS Server
                   NFS
  
Ejemplos reales:
  - Google Drive (nube)
  - Samba (Linux ↔ Windows)
  - OneDrive, Dropbox
```

---

## Ejercicios sugeridos

1. Crear un arbol de directorios con Python y verificar la estructura resultante.
2. Comparar las caracteristicas de NTFS, ext4 y APFS en una tabla.
3. Calcular el desperdicio de espacio en disco con un tamano de cluster dado para 5 archivos de distinto tamano.

## Rubrica de la unidad

| Criterio | 5 | 3 | 1 |
|----------|---|---|---|
| Comprension conceptual | Explica organizacion de archivos, metodos de acceso y sistemas de archivos con precision | Explica parcialmente | Confusiones importantes |
| Implementacion / evidencia | Script funcional que gestiona archivos y directorios correctamente | Implementacion parcial | No ejecuta correctamente |
| Analisis de resultados | Compara sistemas de archivos y evalua fragmentacion con datos | Describe sin profundizar | Sin analisis |
| Calidad tecnica | Codigo claro, manejo de errores y salida documentada | Codigo funcional | Codigo desordenado o sin manejo de errores |

## Mini-proyecto

Construir un script que:

1. Cree una estructura de directorios de ejemplo
2. Genere archivos de distintos tamanos
3. Calcule y reporte el espacio total, utilizado y desperdiciado
4. Compare el resultado entre dos tamanos de cluster diferentes

---

## Archivos de esta unidad

| Archivo | Descripcion |
|---------|-------------|
| [`practica/01_gestion_archivos.py`](./practica/01_gestion_archivos.py) | Gestion de archivos y directorios con Python |
