from funciones import (
    leer_opcion,
    copias_genero,
    busqueda_precio

)

albumes = {
    'AL001' : ['Tierra y mar', 'Los Portenos', 'rock', 2018, 'SonidoSur', True],
    'AL002' : ['Noche Eterna', 'Dark Room', 'metal', 2020, 'NightLabel', False],
    'AL003' : ['Pop Hits 2022', 'Varios', 'pop', 2022, 'GlobalBeats', False],
    'AL004' : ['Alama Latina', 'C. Reyes', 'salsa', 2019, 'RitmoVivo', True],
    'AL005' : ['Jazz en casa', 'The blue trio', 'jazz', 2021, 'BlueNorte', False],
    'AL006' : ['Electronica', 'DJ phantom', 'electronica', 2023, 'WaveSound', False]
}

catalogo = {
    'AL001' : [9990, 8],
    'AL002' : [11990, 0],
    'AL003' : [7990, 15],
    'AL004' : [9990, 4],
    'AL005' : [13990, 2],
    'AL006' : [8990, 7],
}

genero = []

while True:
    print("==========MENU PRINCIPAL==========")
    print("1. Copias por genero")
    print("2. Busqueda de albumes por rango de precio")
    print("3. Actualizar precio de album")
    print("4. Agregar album")
    print("5. Eliminar album")
    print("6. Salir")
    print("=================================")

    opcion = leer_opcion

    if opcion == 1:
        print("1. Copias por genero")

        consultar = input("Ingrese genero a consultar: ").strip().lower()


        print("El total de copias disponibles es de: ")
        copias_genero(albumes, catalogo, genero)
        

    elif opcion == 2:
        print("2. Busqueda de albumes por rango de precio")

        busqueda_precio()

        p_min = int(input("Ingresa precio minimo: "))

        if p_min <=0:
            break
        else:
            print("Debe ingresar valores enteros")





    elif opcion == 3:
        print("3. Actualizar precio de album")

    elif opcion == 4:
        print("4. Agregar album")

    elif opcion == 5:
        print("5. Eliminar album")

    elif opcion == 6:
        print("6. Salir")
        print("Programa finalizado")
        break