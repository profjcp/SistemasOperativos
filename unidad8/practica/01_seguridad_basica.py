# practica/01_seguridad_basica.py
# Unidad 8: Seguridad en Sistemas Operativos
# ===========================================
# Prácticas de: evaluación de contraseñas, hashing, cifrado básico,
# control de acceso y simulación de auditoría.

import hashlib
import os
import re
import json
import datetime
import secrets
import string
from typing import Dict, List, Tuple, Optional


# ==============================================================
# PARTE 1: EVALUACIÓN DE CONTRASEÑAS
# ==============================================================

class EvaluadorContrasena:
    """
    Evalúa la fortaleza de una contraseña según criterios de seguridad.
    También puede generar contraseñas seguras.
    """
    
    PALABRAS_COMUNES = {
        "password", "contraseña", "123456", "qwerty", "admin",
        "usuario", "letmein", "welcome", "monkey", "dragon",
        "abc123", "111111", "master", "pass", "test"
    }
    
    def evaluar(self, contrasena: str) -> Dict:
        """
        Evalúa una contraseña y retorna un informe completo.
        
        Returns:
            Diccionario con puntuación (0-100), nivel y recomendaciones.
        """
        puntaje = 0
        problemas = []
        bien = []
        
        # 1. Longitud
        n = len(contrasena)
        if n < 6:
            problemas.append(f"Muy corta ({n} chars, mínimo 6)")
        elif n < 8:
            puntaje += 10
            problemas.append(f"Corta ({n} chars, recomendado 12+)")
        elif n < 12:
            puntaje += 20
            bien.append(f"Longitud aceptable ({n} chars)")
        else:
            puntaje += 30
            bien.append(f"Buena longitud ({n} chars)")
        
        # 2. Tipos de caracteres
        tiene_minuscula = bool(re.search(r'[a-z]', contrasena))
        tiene_mayuscula = bool(re.search(r'[A-Z]', contrasena))
        tiene_numero    = bool(re.search(r'\d', contrasena))
        tiene_simbolo   = bool(re.search(r'[!@#$%^&*()_+\-=\[\]{};\':"\\|,.<>/?]', contrasena))
        
        tipos = sum([tiene_minuscula, tiene_mayuscula, tiene_numero, tiene_simbolo])
        puntaje += tipos * 15
        
        if tiene_minuscula: bien.append("Tiene minúsculas ✓")
        else: problemas.append("Falta letras minúsculas")
        
        if tiene_mayuscula: bien.append("Tiene mayúsculas ✓")
        else: problemas.append("Falta letras mayúsculas")
        
        if tiene_numero: bien.append("Tiene números ✓")
        else: problemas.append("Falta números")
        
        if tiene_simbolo: bien.append("Tiene símbolos ✓")
        else: problemas.append("Falta símbolos especiales (!@#$...)")
        
        # 3. Palabras comunes
        if contrasena.lower() in self.PALABRAS_COMUNES:
            puntaje = max(0, puntaje - 40)
            problemas.append("⚠️ Es una contraseña MUY COMÚN — cambiarla!")
        
        # 4. Patrones repetitivos
        if re.search(r'(.)\1{2,}', contrasena):
            puntaje -= 10
            problemas.append("Tiene caracteres repetidos (aaa, 111...)")
        
        # 5. Secuencias
        if re.search(r'(012|123|234|345|456|567|678|789|abc|bcd|qwerty)', contrasena.lower()):
            puntaje -= 10
            problemas.append("Tiene secuencias comunes (123, abc, qwerty...)")
        
        puntaje = max(0, min(100, puntaje))
        
        # Nivel
        if puntaje < 30:    nivel = "⛔ MUY DÉBIL"
        elif puntaje < 50:  nivel = "🔴 DÉBIL"
        elif puntaje < 70:  nivel = "🟡 MEDIA"
        elif puntaje < 85:  nivel = "🟢 FUERTE"
        else:               nivel = "🔵 MUY FUERTE"
        
        return {
            "contrasena": "*" * len(contrasena),
            "puntaje": puntaje,
            "nivel": nivel,
            "bien": bien,
            "problemas": problemas
        }
    
    def generar_segura(self, longitud: int = 16) -> str:
        """
        Genera una contraseña criptográficamente segura.
        Usa secrets (más seguro que random para contraseñas).
        """
        alfabeto = string.ascii_letters + string.digits + "!@#$%^&*()_+-="
        
        while True:
            contrasena = ''.join(secrets.choice(alfabeto) for _ in range(longitud))
            # Verificar que tiene todos los tipos necesarios
            if (any(c.islower() for c in contrasena) and
                any(c.isupper() for c in contrasena) and
                any(c.isdigit() for c in contrasena) and
                any(c in "!@#$%^&*()_+-=" for c in contrasena)):
                return contrasena
    
    def imprimir_informe(self, contrasena: str) -> None:
        """Muestra el informe completo de evaluación."""
        resultado = self.evaluar(contrasena)
        
        print(f"\n  Contraseña: {resultado['contrasena']}")
        print(f"  Puntaje:    {resultado['puntaje']}/100")
        print(f"  Nivel:      {resultado['nivel']}")
        
        barra = "█" * (resultado['puntaje'] // 5) + "░" * (20 - resultado['puntaje'] // 5)
        print(f"  [{barra}]")
        
        if resultado['bien']:
            print(f"\n  ✅ Aspectos positivos:")
            for b in resultado['bien']:
                print(f"     • {b}")
        
        if resultado['problemas']:
            print(f"\n  ❌ Problemas encontrados:")
            for p in resultado['problemas']:
                print(f"     • {p}")


# ==============================================================
# PARTE 2: HASHING — ALMACENAMIENTO SEGURO DE CONTRASEÑAS
# ==============================================================

class GestorContrasenas:
    """
    Simula el almacenamiento seguro de contraseñas usando hashing + salt.
    
    NUNCA se debe guardar la contraseña en texto plano.
    Se guarda el HASH de: salt + contraseña.
    
    Al verificar: calcular hash(salt + contraseña_ingresada)
    y comparar con el hash guardado.
    """
    
    def __init__(self):
        self.usuarios: Dict[str, Dict] = {}
    
    def _hash_contrasena(self, contrasena: str, salt: str) -> str:
        """Calcula el hash SHA-256 de salt+contraseña."""
        combinado = (salt + contrasena).encode('utf-8')
        return hashlib.sha256(combinado).hexdigest()
    
    def registrar(self, usuario: str, contrasena: str) -> bool:
        """
        Registra un nuevo usuario. La contraseña NUNCA se guarda en texto plano.
        """
        if usuario in self.usuarios:
            print(f"  ✗ Usuario '{usuario}' ya existe")
            return False
        
        # Generar salt aleatorio (32 bytes = 64 hex chars)
        salt = secrets.token_hex(32)
        hash_pw = self._hash_contrasena(contrasena, salt)
        
        self.usuarios[usuario] = {
            "salt": salt,
            "hash": hash_pw,
            "creado": datetime.datetime.now().isoformat(),
            "intentos_fallidos": 0,
            "bloqueado": False
        }
        
        print(f"  ✓ Usuario '{usuario}' registrado")
        print(f"    Salt:    {salt[:16]}...  (aleatório único)")
        print(f"    Hash:    {hash_pw[:16]}...  (nunca la contraseña real)")
        return True
    
    def iniciar_sesion(self, usuario: str, contrasena: str) -> bool:
        """
        Verifica credenciales. Bloquea tras 3 intentos fallidos.
        """
        if usuario not in self.usuarios:
            print(f"  ✗ Usuario '{usuario}' no existe")
            return False
        
        datos = self.usuarios[usuario]
        
        if datos["bloqueado"]:
            print(f"  ⛔ Cuenta '{usuario}' bloqueada por múltiples intentos fallidos")
            return False
        
        hash_ingresado = self._hash_contrasena(contrasena, datos["salt"])
        
        if hash_ingresado == datos["hash"]:
            datos["intentos_fallidos"] = 0
            print(f"  ✓ Sesión iniciada correctamente como '{usuario}'")
            return True
        else:
            datos["intentos_fallidos"] += 1
            restantes = 3 - datos["intentos_fallidos"]
            
            if restantes <= 0:
                datos["bloqueado"] = True
                print(f"  ⛔ Contraseña incorrecta. Cuenta BLOQUEADA.")
            else:
                print(f"  ✗ Contraseña incorrecta ({restantes} intento(s) restantes)")
            return False
    
    def mostrar_base_datos(self):
        """Muestra cómo se almacenan las contraseñas (sin texto plano)."""
        print("\n  Base de datos de usuarios (así se guardan en disco):")
        print(f"  {'Usuario':<15} {'Hash (primeros 20 chars)':<25} {'Intentos'}")
        print(f"  {'-'*60}")
        for usuario, datos in self.usuarios.items():
            bloq = "🔒" if datos["bloqueado"] else "  "
            print(f"  {usuario:<15} {datos['hash'][:20]}...  {bloq} {datos['intentos_fallidos']}")


# ==============================================================
# PARTE 3: CONTROL DE ACCESO BASADO EN ROLES (RBAC)
# ==============================================================

class SistemaRBAC:
    """
    Simula el Control de Acceso Basado en Roles (RBAC).
    Cada usuario tiene un rol, y cada rol tiene permisos definidos.
    """
    
    PERMISOS_POR_ROL = {
        "administrador": {
            "leer", "escribir", "ejecutar", "eliminar",
            "gestionar_usuarios", "ver_logs", "reiniciar_sistema"
        },
        "docente": {
            "leer", "escribir", "ejecutar", "ver_logs"
        },
        "estudiante": {
            "leer", "ejecutar"
        },
        "invitado": {
            "leer"
        }
    }
    
    def __init__(self):
        self.usuarios_roles: Dict[str, str] = {}
        self.log_accesos: List[Dict] = []
    
    def asignar_rol(self, usuario: str, rol: str) -> bool:
        if rol not in self.PERMISOS_POR_ROL:
            print(f"  ✗ Rol '{rol}' no existe. Roles válidos: {list(self.PERMISOS_POR_ROL.keys())}")
            return False
        self.usuarios_roles[usuario] = rol
        print(f"  ✓ '{usuario}' tiene rol '{rol}'")
        return True
    
    def verificar_permiso(self, usuario: str, accion: str) -> bool:
        """
        Verifica si un usuario puede realizar una acción.
        Registra el intento en el log de auditoría.
        """
        rol = self.usuarios_roles.get(usuario)
        
        if not rol:
            permitido = False
            razon = "usuario no registrado"
        else:
            permisos = self.PERMISOS_POR_ROL[rol]
            permitido = accion in permisos
            razon = f"rol={rol}"
        
        # Registrar en log de auditoría
        entrada_log = {
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "usuario": usuario,
            "accion": accion,
            "resultado": "PERMITIDO" if permitido else "DENEGADO",
            "razon": razon
        }
        self.log_accesos.append(entrada_log)
        
        if permitido:
            print(f"  ✓ [{usuario}] puede '{accion}' ({razon})")
        else:
            print(f"  ✗ [{usuario}] NO puede '{accion}' ({razon})")
        
        return permitido
    
    def mostrar_log(self):
        """Muestra el log de auditoría."""
        print(f"\n  Log de auditoría ({len(self.log_accesos)} entradas):")
        print(f"  {'Timestamp':<22} {'Usuario':<12} {'Acción':<22} {'Resultado'}")
        print(f"  {'-'*75}")
        for entrada in self.log_accesos:
            emoji = "✓" if entrada["resultado"] == "PERMITIDO" else "✗"
            print(f"  {entrada['timestamp']:<22} {entrada['usuario']:<12} "
                  f"{entrada['accion']:<22} {emoji} {entrada['resultado']}")


# ==============================================================
# DEMO PRINCIPAL
# ==============================================================

def main():
    print("\n" + "🔐 " * 20)
    print("  PRÁCTICA: SEGURIDAD EN SISTEMAS OPERATIVOS")
    print("  Unidad 8 — Sistemas Operativos")
    print("🔐 " * 20)
    
    # ---- Evaluación de contraseñas ----
    print("\n" + "="*55)
    print("  1. EVALUACIÓN DE CONTRASEÑAS")
    print("="*55)
    
    evaluador = EvaluadorContrasena()
    
    contraseñas_prueba = [
        "123456",
        "juan1990",
        "Bolivia2024",
        "J!u4n_S@linas#2024",
    ]
    
    for pw in contraseñas_prueba:
        evaluador.imprimir_informe(pw)
    
    print(f"\n  Contraseña generada automáticamente (segura):")
    for _ in range(3):
        pw = evaluador.generar_segura(16)
        resultado = evaluador.evaluar(pw)
        print(f"    {pw}  →  {resultado['nivel']} ({resultado['puntaje']}/100)")
    
    # ---- Almacenamiento seguro ----
    print("\n" + "="*55)
    print("  2. HASHING — ALMACENAMIENTO SEGURO")
    print("="*55)
    
    gestor = GestorContrasenas()
    gestor.registrar("juan",     "Bolivia2024!")
    gestor.registrar("maria",    "M4r!a_Segura#99")
    gestor.registrar("admin",    "4dm!n_S0")
    
    gestor.mostrar_base_datos()
    
    print(f"\n  Intentos de inicio de sesión:")
    gestor.iniciar_sesion("juan",  "Bolivia2024!")   # ✓ correcto
    gestor.iniciar_sesion("juan",  "123456")          # ✗ incorrecto
    gestor.iniciar_sesion("maria", "errada")          # ✗
    gestor.iniciar_sesion("maria", "errada")          # ✗
    gestor.iniciar_sesion("maria", "errada")          # ⛔ bloqueada
    gestor.iniciar_sesion("maria", "M4r!a_Segura#99") # sigue bloqueada
    
    # ---- Control de acceso RBAC ----
    print("\n" + "="*55)
    print("  3. CONTROL DE ACCESO POR ROLES (RBAC)")
    print("="*55)
    
    rbac = SistemaRBAC()
    rbac.asignar_rol("admin_juan",    "administrador")
    rbac.asignar_rol("prof_maria",    "docente")
    rbac.asignar_rol("alumno_pedro",  "estudiante")
    rbac.asignar_rol("visitante",     "invitado")
    
    print(f"\n  Intentando diversas acciones:")
    acciones = [
        ("admin_juan",   "reiniciar_sistema"),
        ("admin_juan",   "gestionar_usuarios"),
        ("prof_maria",   "ver_logs"),
        ("prof_maria",   "eliminar"),
        ("alumno_pedro", "leer"),
        ("alumno_pedro", "escribir"),
        ("visitante",    "leer"),
        ("visitante",    "ejecutar"),
        ("desconocido",  "leer"),
    ]
    
    for usuario, accion in acciones:
        rbac.verificar_permiso(usuario, accion)
    
    rbac.mostrar_log()
    
    # ---- Resumen de conceptos ----
    print(f"\n{'='*55}")
    print("  CONCEPTOS CLAVE DE SEGURIDAD:")
    print(f"{'='*55}")
    print("  1. NUNCA guardar contraseñas en texto plano → usar hash+salt")
    print("  2. Bloquear cuentas tras intentos fallidos repetidos")
    print("  3. Principio de mínimo privilegio → dar solo los permisos necesarios")
    print("  4. Auditar todos los accesos → logs para investigar incidentes")
    print("  5. Contraseñas fuertes: largas, combinadas, únicas por servicio")


if __name__ == "__main__":
    main()
