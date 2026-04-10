import os
import subprocess

def ejecutar_comando(comando):
    """Ejecuta un comando en la terminal y muestra lo que está haciendo."""
    print(f"\n> Ejecutando: {comando}")
    # Ejecutamos el comando
    resultado = subprocess.run(comando, shell=True, text=True)
    if resultado.returncode != 0:
        print(f"⚠️ Ocurrió un error al ejecutar: {comando}")
        return False
    return True

def agente_github():
    print("="*50)
    print("🤖 BIENVENIDO AL AGENTE INTERACTIVO DE GITHUB 🤖")
    print("="*50)

    # 1. Verificar si ya es un repositorio Git
    if not os.path.exists(".git"):
        print("\n[Paso 1] Inicializando el repositorio Git local...")
        ejecutar_comando("git init")
    else:
        print("\n[Paso 1] El repositorio Git ya está inicializado.")

    # 2. Pedir la URL del repositorio
    print("\n[Paso 2] Configuración de la URL del Repositorio.")
    url_repo = input("Ingresa la URL remota de GitHub (ej. https://github.com/tu_usuario/tu_repo.git): ").strip()
    
    if url_repo:
        # Quitamos el origen anterior de forma silenciosa por si ya existía uno diferente
        subprocess.run("git remote remove origin", shell=True, capture_output=True)
        # Agregamos la nueva URL
        if not ejecutar_comando(f"git remote add origin {url_repo}"):
            print("No se pudo agregar la URL del repositorio remoto. Saliendo...")
            return
    else:
        print("\n⚠️ No ingresaste una URL. El script intentará continuar con la URL que ya esté configurada.")

    # 3. Archivos y Commit
    print("\n[Paso 3] Preparando archivos y creando Commit.")
    mensaje_commit = input("Ingresa el mensaje de tu commit (ej. 'Primer commit'): ").strip()
    
    if not mensaje_commit:
        print("Usando mensaje por defecto: 'Actualización del proyecto'")
        mensaje_commit = "Actualización del proyecto"

    # Agregamos todos los archivos (respetará el .gitignore)
    ejecutar_comando("git add .")
    
    # Hacemos el commit
    ejecutar_comando(f'git commit -m "{mensaje_commit}"')

    # 4. Configurar la Rama (Branch) y Subir 
    print("\n[Paso 4] Configuración de la Rama (Branch).")
    rama = input("¿A qué rama quieres subir el código? (Presiona Enter para usar 'main'): ").strip()
    
    if not rama:
        rama = "main"

    # Nos aseguramos de renombrar nuestra rama actual a la seleccionada
    ejecutar_comando(f"git branch -M {rama}")
    
    # Finalmente, hacemos el 'push' a GitHub
    print(f"\n[Paso 5] Subiendo tu proyecto a GitHub en la rama '{rama}'...")
    exito = ejecutar_comando(f"git push -u origin {rama}")

    if exito:
        print("\n✅ ¡LISTO! Tu proyecto ha sido enviado a GitHub exitosamente.")
        print(f"Puedes verlo en tu repositorio en la rama '{rama}'.")
    else:
        print("\n❌ Hubo un fallo al subir. Asegúrate de tener permisos o haber iniciado sesión en Git.")

if __name__ == "__main__":
    agente_github()
