continuar = True

while continuar:
  num1 = float(input("Ingresa el primer número: "))
  operador = input("Ingresa el operador (+, -, *, /): ")
  num2 = float(input("Ingresa el segundo número: "))

  if operador == "+":
    print("Resultado:", num1 + num2)
  elif operador == "-":
    print("Resultado:", num1 - num2)
  elif operador == "*":
    print("Resultado:", num1 * num2)
  elif operador == "/":
    print("Resultado:", num1 / num2 if num2 != 0 else "Error: División por cero")
  else:
    print("Operación no válida.")

  respuesta = input(
      "¿Deseas realizar otra operación? (s/n): "
  ).lower()  #
  if respuesta != "s":
    continuar = False
    print("¡Hasta luego!")