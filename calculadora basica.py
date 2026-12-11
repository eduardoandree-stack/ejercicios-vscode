print ("calculadora basica")
print (" +, -, *, /")

num1 = float(input("ingrese el primer numero: "))
operador = input("ingrese el operador  (+, -, *, /): ")
num2 = float(input("ingrese el segundo numero: "))


if operador == "+":
    operador = (num1 + num2)
elif operador == "-":
    operador = (num1 - num2)
elif operador == "*":
    operador = (num1 * num2)
elif operador == "/":
    operador = (num1 / num2)        
else:
    operador = 'error'

if operador != 'error':
    print(f"resultado del operador '{operador}' es: {operador}")
else:
    print(f"error al elegir el operador. los operadores son +, -, *, /")