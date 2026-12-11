def main():
    operacion = ""
    respuesta = ""
    continuar = True
    lista_operadores = ("+", "-", "*", "/")
    diccionario_operadores = {"+": "suma", "-": "resta", "*": "multiplicacion", "/": "division"}

    print("Bienvenido a la calculadora en Python para examen")
    print("")

    while continuar:
        while True:
            operacion = input("¿Qué operación desea realizar? (+, -, *, /): ")
            if operacion in lista_operadores:
                break
            print("error, ingrese un operador valido (+, -, *, /): ")

        print("")
        numero1 = float(input("ingresar el numero1: "))
        numero2 = float(input("ingresar el numero2: "))

        print("")
        match operacion:
            case "+":
                resultado = numero1 + numero2
            case "-":
                resultado = numero1 - numero2
            case "*":
                resultado = numero1 * numero2
            case "/":
                if numero2 != 0:
                    resultado = numero1 / numero2
                else:
                    resultado = numero1 / 1
            case _:
                operacion = "error"

        if operacion != "error":
            print(f"El resultado de la operacion {diccionario_operadores[operacion]} es: {resultado}")
        else:
            print("error al elegir el operador. los operadores son +, -, *, /")

        print("espero poder haber ayudado en su problema matematico")
        print("")

        respuesta = input("¿Desea realizar otra operacion matematica s/n?: ").lower()
        if respuesta != "s":
            continuar = False

    print("hasta luego\n")

if __name__ == '__main__':
    main()