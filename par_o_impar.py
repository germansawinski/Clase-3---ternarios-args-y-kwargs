while True:
    try:
        numero = int(input("Ingresa un número entero: "))
        resultado = "Par" if (numero % 2) == 0 else "Impar"
        print(f"El número {numero} es {resultado}.")
        break
    except ValueError:
        print ("Por favor ingrese un número entero")