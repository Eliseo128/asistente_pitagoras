import os
import subprocess
import sys

def ejecutar_comando(comando):
    """Ejecuta un comando en la terminal y muestra lo que está haciendo."""
    print(f"\n> Ejecutando: {comando}")
    resultado = subprocess.run(comando, shell=True, text=True)
    if resultado.returncode != 0:
        print(f"⚠️ Ocurrió un error al ejecutar: {comando}")
        return False
    return True

def agente_entorno_virtual():
    print("="*55)
    print("🐍 AGENTE CREADOR DE ENTORNO VIRTUAL EN PYTHON 🐍")
    print("="*55)

    # 1. Pedir el nombre del entorno
    nombre_venv = input("\n[Paso 1] ¿Qué nombre quieres darle a tu entorno virtual?\n(Presiona Enter para usar 'venv'): ").strip()
    if not nombre_venv:
        nombre_venv = "venv"

    # Verificar si ya existe
    if os.path.exists(nombre_venv):
        print(f"\n⚠️ El directorio '{nombre_venv}' ya existe. Parece que ya tienes un entorno virtual ahí.")
        print("Si quieres crear uno nuevo, bórralo primero o elige otro nombre.")
    else:
        # 2. Crear el entorno virtual
        print(f"\n[Paso 2] Creando el entorno virtual '{nombre_venv}'... (Esto puede tardar unos segundos)")
        
        # sys.executable usa el mismo Python que está corriendo este script
        comando_crear = f'"{sys.executable}" -m venv {nombre_venv}'
        
        if ejecutar_comando(comando_crear):
            print(f"\n✅ ¡Entorno virtual '{nombre_venv}' creado exitosamente!")
            
            # 3. Ignorar el entorno virtual en Git
            print("\n[Paso 3] Configurando exclusión de Git...")
            if os.path.exists(".gitignore"):
                with open(".gitignore", "r") as f:
                    contenido_gitignore = f.read()
                
                if f"{nombre_venv}/" not in contenido_gitignore:
                    with open(".gitignore", "a") as f:
                        f.write(f"\n# Entorno Virtual\n{nombre_venv}/\n")
                    print(f"  -> '{nombre_venv}/' añadido a tu archivo .gitignore para no subirlo a GitHub.")
                else:
                    print(f"  -> '{nombre_venv}/' ya estaba ignorado en .gitignore.")
            else:
                with open(".gitignore", "w") as f:
                    f.write(f"# Entorno Virtual\n{nombre_venv}/\n")
                print(f"  -> Archivo .gitignore creado ignorando '{nombre_venv}/'.")

            # 4. Crear un requirements.txt vacío si no existe
            if not os.path.exists("requirements.txt"):
                print("\n[Paso 4] Generando archivo requirements.txt básico...")
                with open("requirements.txt", "w") as f:
                    f.write("# Aquí puedes agregar tus dependencias externas (ej. requests, pandas)\n")
                print("  -> Archivo requirements.txt creado.")

            # INSTRUCCIONES DE ACTIVACIÓN (Muy importante)
            print("\n" + "="*55)
            print("💡 CÓMO ACTIVAR TU NUEVO ENTORNO VIRTUAL 💡")
            print("="*55)
            print("NOTA: Un script no puede activar el entorno virtual automáticamente por ti")
            print("en la terminal actual, porque modificaría otra instancia de la consola.")
            print("\nPara activar tu entorno, debes COPIAR, PEGAR y presionar ENTER con el siguiente comando en tu terminal:\n")
            
            if os.name == "nt": # Si estás en Windows
                print(f"    .\\{nombre_venv}\\Scripts\\activate")
            else: # Si estás en Mac/Linux
                print(f"    source {nombre_venv}/bin/activate")
                
            print("\nY cuando termines de trabajar, para salirte del entorno solo escribe:")
            print("    deactivate")
            print("="*55)
        else:
            print("\n❌ Hubo un problema al intentar crear el entorno virtual.")

if __name__ == "__main__":
    agente_entorno_virtual()
