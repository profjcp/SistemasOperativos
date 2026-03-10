# Unidad 8 · Seguridad en Sistemas Operativos

## 🎯 Objetivo

Comprender los principios de seguridad en sistemas operativos: amenazas, herramientas de protección, tipos de seguridad y cómo diseñar un plan de seguridad.

---

## Introducción a la Seguridad

La **seguridad en sistemas operativos** es el conjunto de mecanismos que protegen los recursos del sistema (CPU, memoria, disco, red) contra accesos no autorizados, daños accidentales o ataques maliciosos.

```
Triángulo CIA de la Seguridad:

           Confidencialidad
               /\
              /  \
             /    \
            /      \
           /________\
   Integridad    Disponibilidad

Confidencialidad: solo quien debe, puede ver la información
Integridad:       la información no ha sido alterada
Disponibilidad:   el sistema funciona cuando se necesita
```

---

## Funciones Principales de la Seguridad

| Función | Descripción | Mecanismo |
|---------|-------------|-----------|
| **Autenticación** | Verificar identidad del usuario | Contraseñas, PIN, biometría |
| **Autorización** | Controlar qué puede hacer cada usuario | Permisos, ACLs, roles |
| **Auditoría** | Registrar qué hizo cada usuario | Logs del sistema |
| **Cifrado** | Proteger datos en tránsito y reposo | AES, RSA, TLS |
| **Integridad** | Verificar que los datos no fueron alterados | Hash, firmas digitales |

---

## Herramientas de Seguridad

### En Windows
```
Herramienta                  Función
─────────────────────────────────────────────────────
Windows Defender / Antivirus Detectar y eliminar malware
Firewall de Windows          Controlar tráfico de red
BitLocker                    Cifrar disco completo
Centro de Seguridad          Panel centralizado de seguridad
Event Viewer (Visor eventos) Auditar actividad del sistema
Administrador de usuarios    Gestión de cuentas y contraseñas
```

### En Linux/Unix
```
Herramienta    Función
────────────────────────────────────────────────────
ufw / iptables Firewall
fail2ban       Bloquear IPs con intentos fallidos de login
SELinux/AppArmor Control de acceso obligatorio (MAC)
auditd         Registro de auditoría del kernel
gpg            Cifrado y firmas digitales
openssl        Certificados y cifrado SSL/TLS
chmod/chown    Gestión de permisos de archivos
sudo           Ejecutar comandos como superusuario
```

---

## Tipos de Seguridad

### Seguridad Física
Protección del hardware contra acceso físico no autorizado.
```
✓ Cerraduras, cámaras, guardias
✓ Control de acceso a salas de servidores
✓ Protección contra desastres (inundaciones, incendios)
✓ UPS (alimentación ininterrumpida)
```

### Seguridad Lógica
Protección del software y datos mediante controles de acceso.
```
✓ Contraseñas fuertes (mínimo 12 caracteres, mayúsculas, números, símbolos)
✓ Autenticación de dos factores (2FA)
✓ Control de acceso basado en roles (RBAC)
✓ Cifrado de datos sensibles
✓ Actualizaciones y parches de seguridad
```

### Seguridad de Red
Protección de las comunicaciones entre sistemas.
```
✓ Firewall (filtrar tráfico por IP, puerto, protocolo)
✓ VPN (cifrar comunicaciones remotas)
✓ IDS/IPS (detectar/prevenir intrusiones)
✓ Segmentación de red (VLAN)
✓ DMZ (zona desmilitarizada para servidores públicos)
```

### Seguridad de Aplicaciones
Protección a nivel de software.
```
✓ Validación de entradas (prevenir SQL Injection, XSS)
✓ Principio de mínimo privilegio
✓ Auditoría de código
✓ Actualizaciones regulares
```

---

## Identificación de Amenazas

### Tipos de malware

| Tipo | Descripción | Ejemplo |
|------|-------------|---------|
| **Virus** | Se replica insertándose en archivos legítimos | CIH, ILOVEYOU |
| **Gusano** | Se propaga por red sin necesidad de archivos | WannaCry, Blaster |
| **Troyano** | Parece legítimo pero tiene código malicioso | Back Orifice |
| **Ransomware** | Cifra archivos y pide rescate | WannaCry, Ryuk |
| **Spyware** | Roba información del usuario | Keyloggers |
| **Rootkit** | Se oculta a nivel de kernel | Necurs |
| **Adware** | Muestra anuncios no deseados | Gator |

### Tipos de ataques

```
Fuerza bruta:      probar todas las combinaciones de contraseña
Diccionario:       probar contraseñas de una lista predefinida
Phishing:          engañar al usuario para que entregue credenciales
Man-in-the-Middle: interceptar comunicación entre dos partes
DoS/DDoS:          saturar un servicio hasta dejarlo inoperable
Inyección SQL:     insertar código SQL malicioso en formularios
Buffer Overflow:   desbordar un buffer para ejecutar código arbitrario
Ingeniería social: manipular a personas para obtener información
```

---

## Roles y Funciones en un Plan de Seguridad

```
Plan de Seguridad de la Información
        │
        ├── Políticas de seguridad
        │   ├── Política de contraseñas
        │   ├── Política de uso aceptable
        │   └── Política de respaldos
        │
        ├── Roles y responsabilidades
        │   ├── CISO (Chief Information Security Officer)
        │   ├── Administrador de sistemas
        │   ├── Administrador de seguridad
        │   └── Usuario final
        │
        ├── Controles técnicos
        │   ├── Firewall, antivirus, cifrado
        │   └── Respaldos automáticos
        │
        └── Plan de respuesta a incidentes
            ├── Detección
            ├── Contención
            ├── Erradicación
            └── Recuperación
```

### Políticas de contraseñas recomendadas

```
✓ Mínimo 12 caracteres
✓ Mezcla de: mayúsculas, minúsculas, números, símbolos
✓ No usar palabras del diccionario
✓ No repetir las últimas 10 contraseñas
✓ Cambiar cada 90 días
✓ Bloquear cuenta tras 5 intentos fallidos
✓ Usar gestor de contraseñas

Ejemplo de contraseña débil:  "juan1990"
Ejemplo de contraseña fuerte: "J!u4n_S@linas#2024"
```

---

## 📁 Archivos de esta unidad

| Archivo | Descripción |
|---------|-------------|
| [`practica/01_seguridad_basica.py`](./practica/01_seguridad_basica.py) | Hashing, cifrado y evaluación de contraseñas |
| [`practica/02_auditoria_sistema.py`](./practica/02_auditoria_sistema.py) | Auditoría y logs del sistema |
| [`practica/enunciados.md`](./practica/enunciados.md) | Ejercicios de seguridad |
