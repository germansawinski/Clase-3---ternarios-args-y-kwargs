lista_de_palabras = []
print("Por favor, ingresa 6 palabras, una a la vez.")
for i in range(6):
    palabra = input(f"Palabra #{i + 1}: ")
    lista_de_palabras.append(palabra)  

def buscar_con_args(*args):
    try:
        palabra_a_buscar = args[0]
        lista_de_palabras = args[1:]
        resultado = "¡Sí! La palabra está en la lista." if palabra_a_buscar in lista_de_palabras else "No. La palabra no está en la lista."
        return resultado, lista_de_palabras
    except IndexError:
        return "Error: Faltan argumentos. Asegúrate de pasar la palabra a buscar y la lista.", []
    
palabra_a_buscar = input("\nIngresa la palabra a buscar: ")
argumentos_para_funcion = (palabra_a_buscar,) + tuple(lista_de_palabras)
mensaje_resultado, lista_final = buscar_con_args(*argumentos_para_funcion)
print(f"\n{mensaje_resultado}")
respuesta = input("\n¿Quieres ver la lista completa? (s/n): ")
mensaje = f"La lista es: {lista_de_palabras}" if respuesta.lower() == 's' else ''
print(mensaje)