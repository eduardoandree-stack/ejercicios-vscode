def factorial_iterativo(n: int) -> int:
    if n < 0:
        raise ValueError("n debe ser un entero no negativo")
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado

factorial_iterativo(3)

    