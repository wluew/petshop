"""
Script de validación para verificar que el proyecto PetTech esté correctamente configurado
"""

import os
import sys
import json

def check_file_exists(filepath, description):
    """Verifica si un archivo existe"""
    if os.path.exists(filepath):
        print(f"[OK] {description}: OK")
        return True
    else:
        print(f"[X] {description}: NO ENCONTRADO")
        return False

def check_json_valid(filepath, description):
    """Verifica si un archivo JSON es valido"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            json.load(f)
        print(f"[OK] {description}: JSON VALIDO")
        return True
    except json.JSONDecodeError as e:
        print(f"[X] {description}: JSON INVALIDO - {e}")
        return False
    except FileNotFoundError:
        print(f"[X] {description}: ARCHIVO NO ENCONTRADO")
        return False

def check_env_file():
    """Verifica el archivo .env"""
    env_path = os.path.join('backend', '.env')
    if not os.path.exists(env_path):
        print(f"[!] Archivo .env: NO ENCONTRADO (usa .env.example como plantilla)")
        return False
    
    with open(env_path, 'r') as f:
        content = f.read()
        if 'GROQ_API_KEY' in content and 'your_groq_api_key_here' not in content:
            print(f"[OK] Archivo .env: CONFIGURADO")
            return True
        else:
            print(f"[!] Archivo .env: NECESITA CONFIGURACION (agrega tu GROQ_API_KEY)")
            return False

def check_venv():
    """Verifica el entorno virtual de Python"""
    venv_path = os.path.join('backend', 'venv')
    if os.path.exists(venv_path):
        print(f"[OK] Entorno virtual Python: OK")
        return True
    else:
        print(f"[!] Entorno virtual Python: NO ENCONTRADO (ejecuta setup.bat)")
        return False

def check_node_modules():
    """Verifica las dependencias de Node.js"""
    if os.path.exists('node_modules'):
        print(f"[OK] Dependencias Node.js: OK")
        return True
    else:
        print(f"[!] Dependencias Node.js: NO ENCONTRADAS (ejecuta: npm install)")
        return False

def main():
    print("=" * 60)
    print("  VALIDACION DEL PROYECTO PETTECH")
    print("=" * 60)
    print()
    
    checks_passed = 0
    total_checks = 0
    
    # Verificar estructura de archivos
    print("[*] Verificando estructura de archivos...")
    print("-" * 60)
    
    files_to_check = [
        ('backend/main.py', 'Backend principal'),
        ('backend/requirements.txt', 'Dependencias Python'),
        ('backend/.env.example', 'Plantilla de configuracion'),
        ('src/App.jsx', 'Componente principal React'),
        ('src/App.css', 'Estilos principales'),
        ('src/main.jsx', 'Punto de entrada React'),
        ('src/data/inventory.json', 'Inventario de productos'),
        ('index.html', 'HTML principal'),
        ('package.json', 'Configuracion Node.js'),
        ('README.md', 'Documentacion'),
    ]
    
    for filepath, description in files_to_check:
        total_checks += 1
        if check_file_exists(filepath, description):
            checks_passed += 1
    
    print()
    
    # Verificar archivos JSON
    print("[*] Verificando archivos JSON...")
    print("-" * 60)
    
    json_files = [
        ('src/data/inventory.json', 'Inventario'),
        ('package.json', 'Package.json'),
    ]
    
    for filepath, description in json_files:
        total_checks += 1
        if check_json_valid(filepath, description):
            checks_passed += 1
    
    print()
    
    # Verificar configuración
    print("[*] Verificando configuracion...")
    print("-" * 60)
    
    total_checks += 1
    if check_env_file():
        checks_passed += 1
    
    total_checks += 1
    if check_venv():
        checks_passed += 1
    
    total_checks += 1
    if check_node_modules():
        checks_passed += 1
    
    print()
    print("=" * 60)
    print(f"  RESULTADO: {checks_passed}/{total_checks} verificaciones pasadas")
    print("=" * 60)
    print()
    
    if checks_passed == total_checks:
        print("[OK] Todo esta configurado correctamente!")
        print()
        print("Proximos pasos:")
        print("1. Ejecuta: start-backend.bat")
        print("2. Ejecuta: start-frontend.bat")
        print("3. Abre: http://localhost:5173")
        return 0
    else:
        print("[!] Hay algunos problemas que necesitan atencion.")
        print()
        print("Recomendaciones:")
        if not check_venv() or not check_node_modules():
            print("- Ejecuta: setup.bat (para configuracion inicial)")
        if not check_env_file():
            print("- Configura: backend/.env con tu GROQ_API_KEY")
        return 1

if __name__ == "__main__":
    sys.exit(main())
