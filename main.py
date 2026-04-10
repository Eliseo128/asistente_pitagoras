from memoria import crear_tabla, mostrar_historial
from agente import explicar, resolver_hipotenusa, resolver_cateto

def menu():
    crear_tabla()
    
    while True:
        print("\n--- ASISTENTE PITÁGORAS ---")
        print("1. Explicar teorema")
        print("2. Calcular hipotenusa")
        print("3. Calcular cateto")
        print("4. Ver historial")
        print("5. Salir")
        
        opcion = input("Selecciona una opción: ")
        
        if opcion == "1":
            explicar()
        elif opcion == "2":
            resolver_hipotenusa()
        elif opcion == "3":
            resolver_cateto()
        elif opcion == "4":
            historial = mostrar_historial()
            print("\n--- HISTORIAL DE CONSULTAS ---")
            if not historial:
                print("El historial está vacío.")
            else:
                for fila in historial:
                    print(f"[ID: {fila[0]}] Operación: {fila[1]} | Resultado: {fila[2]}")
        elif opcion == "5":
            print("Saliendo del asistente...")
            break
        else:
            print("Opción inválida")

menu()