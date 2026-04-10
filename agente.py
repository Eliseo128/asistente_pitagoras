from utilidades import calcular_hipotenusa, calcular_cateto
from memoria import guardar

def explicar():
    texto = "El teorema de Pitágoras establece que en un triángulo rectángulo: a^2 + b^2 = c^2"
    print(texto)
    guardar("Explicación", texto)

def resolver_hipotenusa():
    a = float(input("Ingresa cateto a: "))
    b = float(input("Ingresa cateto b: "))
    
    c = calcular_hipotenusa(a, b)
    resultado = f"Hipotenusa = {c}"
    
    print(resultado)
    guardar(f"Hipotenusa con a={a}, b={b}", resultado)

def resolver_cateto():
    c = float(input("Ingresa hipotenusa: "))
    a = float(input("Ingresa un cateto: "))
    
    b = calcular_cateto(c, a)
    resultado = f"Cateto faltante = {b}"
    
    print(resultado)
    guardar(f"Cateto con c={c}, a={a}", resultado)