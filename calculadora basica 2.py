print ("calculadora basica")
print ("+, -, *, /")

numero1 = float(input("ingresa el primer numero: "))
numero2 = float(input("ingresa el segundo numero: "))
operacion = input ("ingrese la operacion (+, -, *, /)")

if operacion == "+" :
    resultado = numero1 + numero2
elif operacion == "-" :
    resultado = numero1 - numero2
elif operacion == "*" :
    resultado = numero1 * numero2
elif operacion == "/" :
    if numero2 == 0:
        resultado = "error: no se puede dividir por 0"
    else:
        resultado = numero1 / numero2



else:
    resultado = "operacion no valida"
    
print("resulatdo: ", resultado)
    
        
    


    
