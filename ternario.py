while True:
    try:
        num1 = int(input ("Por favor, ingrese un valor numérico :"))
        num2 = int(input ("Por favor, ingrese otro valor numérico :"))
        break
    except ValueError:
        print ("Error, ingrese valores numéricos únicamente")
comparacion = "Los números son iguales" if num1 == num2 else f"El mayor es {num1}" if num1 > num2 else f"El mayor es {num2}"
print (f"El resultado de la comparacion es: {comparacion}")