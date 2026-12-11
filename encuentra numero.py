def encuentra_numero(numero):
    numero_minimo = min(numero)
    numero_maximo = max(numero)
    faltan = []
    for i in range(numero_minimo, numero_maximo +1):
        if i not in numero:
            faltan.append(i)
    return faltan

numero = [2, 4, 7]
faltan = encuentra_numero(numero)
print(f"faltan: {faltan}, encuentra_numero: {numero}")
    
    
    
    