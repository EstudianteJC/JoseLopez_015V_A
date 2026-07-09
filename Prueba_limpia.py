def leer_opcion():
    while True:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Stock por plataforma ")
        print("2. Búsqueda de juegos por rango de precio ")
        print("3. Actualizar precio de juego ")
        print("4. Agregar juego ")
        print("5. Eliminar juego ")
        print("6. Salir ")
        print("=====================================")
        
        try:
            opcion = int(input("Ingrese una opción: "))
            if opcion <= 0 or opcion > 6:
                print("Debe seleccionar una opción válida")
            else:
                return opcion
        except ValueError:
            print("Debe seleccionar una opción válida")


def consultar_stock_plataforma(plataforma_buscada, dic_juegos, dic_inventario):
    
    plataforma_buscada = plataforma_buscada.strip().lower() 
    cantidad_plataforma = 0

    
    for codigo_juego, juego in dic_juegos.items():
        
        if juego[1].lower() == plataforma_buscada:
            
            if codigo_juego in dic_inventario:
                cantidad_plataforma += dic_inventario[codigo_juego][1]

    print(f"La cantidad de juegos disponibles para la plataforma '{plataforma_buscada.upper()}' es: {cantidad_plataforma}")


def busqueda_precio(precio_min, precio_max, dic_juegos, dic_inventario):
    lista_juegos_rango = []
    
    
    for codigo_inventario, juego_inventario in dic_inventario.items():
        precio = juego_inventario[0]
        stock = juego_inventario[1]

        
        if precio >= precio_min and precio <= precio_max and stock > 0:
            
            if codigo_inventario in dic_juegos:
                juego = dic_juegos[codigo_inventario]
                lista_juegos_rango.append(f"{juego[0]} -- {codigo_inventario}")
    
    print("--- Resultados de la búsqueda ---")
    if len(lista_juegos_rango) > 0:
        lista_juegos_rango.sort()
        for juego_formateado in lista_juegos_rango:
            print(juego_formateado)
    else:
        print("No hay juegos en ese rango de precios con stock disponible.")


def buscar_codigo(codigo_buscado, dic_inventario):
    codigo_buscado = codigo_buscado.strip().upper()

    return codigo_buscado in dic_inventario


def eliminar_juego(codigo_buscado, diccionario_arreglos, diccionario_bodega):
    codigo_buscado = codigo_buscado.strip().upper()
    
    
    if buscar_codigo(codigo_buscado, diccionario_bodega):
        del diccionario_arreglos[codigo_buscado]
        del diccionario_bodega[codigo_buscado]
        return True
    return False


dic_juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
}

dic_inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
}


while True:
    opcion = leer_opcion()

    if opcion == 1:
        plataforma_ingresada = input("Ingresa la plataforma que deseas buscar ( PC, Switch, PS5): ")
        consultar_stock_plataforma(plataforma_ingresada, dic_juegos, dic_inventario)


    
    elif opcion == 2:
        try:
            rango_minimo = int(input("Ingresa el precio mínimo buscado: "))
            rango_maximo = int(input("Ingresa el precio máximo buscado: "))

            if rango_minimo < 0 or rango_minimo > rango_maximo:
                print("El rango mínimo debe ser mayor o igual a cero y menor que el rango máximo.")
            else:
                busqueda_precio(rango_minimo, rango_maximo, dic_juegos, dic_inventario)
        except ValueError:
            print("Debe ingresar valores numéricos enteros.")

    elif opcion == 3:
        codigo_actualizar = input("Ingresa el código del juego a actualizar (ej: G001): ")
        if buscar_codigo(codigo_actualizar, dic_inventario):
            try:
                nuevo_precio = int(input("Ingresa el nuevo precio: "))
                if nuevo_precio < 0:
                    print("El precio no puede ser negativo.")
                else:
                    actualizar_precio(codigo_actualizar, nuevo_precio, dic_inventario)
                    print(f"Precio actualizado. {codigo_actualizar.upper()}.")
            except ValueError:
                print("El precio debe ser un número entero")
        else:
            print("El código de juego no existe")







    elif opcion == 5:
        codigo_eliminar = input("Ingresa el código del juego a eliminar (ej: G001): ")
        eliminado = eliminar_juego(codigo_eliminar, dic_juegos, dic_inventario)

        if eliminado:
            print(f"Juego {codigo_eliminar.upper()} eliminado exitosamente de ambos registros.")
        else:
            print("El código ingresado no existe en la base de datos.")



    elif opcion == 6:
        print("Programa finalizadoo.")
        break