def procesar_informacion(**kwargs):
    print("Error: No se ha proporcionado ningún dato.") if not kwargs else [print(f"- {clave}: {valor}") for clave, valor in kwargs.items()]

opcion = input("Por favor, elige una opción (1 o 2): ")

if opcion == '1':
    resultado = procesar_informacion(nombre="German", edad=33)
    print(resultado)
elif opcion == '2':
    resultado = procesar_informacion()
else:
    print("\nOpción no válida. Por favor, elige 1 o 2.")