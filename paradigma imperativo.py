resultado = []
palabra = ""
texto = "hola estudiantes"

for letra in texto:
    if letra == " ":
        resultado.append(palabra)
        palabra = ""
    else:
        palabra += letra

resultado.append(palabra)
print(resultado)
