def calcular_suma_naturales(n: int) -> int:
    suma = 0
    
    # El rango va desde 1 hasta n (n + 1 es exclusivo)
    for i in range(1, n + 1):
        suma += i
        
    return suma

# Ejemplo de uso:
numero = 5
resultado = calcular_suma_naturales(numero)
print(f"La suma de los primeros {numero} números naturales es: {resultado}")
