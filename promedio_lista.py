def promedio (*args):
    return sum (args) / len (args) if args else 0
lista = []
print("Ingresa los números para calcular su promedio (escribe 'listo' cuando termines):")
while True:
    entrada = input("Ingresa un número: ")
    if entrada.lower() == 'listo':
        break
    try:
        numero = float(entrada)
        lista.append(numero)
    except ValueError:
        print("Entrada no válida. Por favor, ingresa un número o 'listo'.")
promedio1 = promedio(*lista)
mensaje = f"El promedio de {lista} es: {promedio1}" if lista else "No se ingresaron números. El promedio es 0."
print(mensaje)