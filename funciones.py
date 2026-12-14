
def leer_opcion(opcion):
    while True:
        try:
            opcion = int(input("Ingresa una opcion (1-6): "))

            if 1 <= opcion <= 6:
                break
            else:
                print("Error, debe ser un numero entero del 1 a 6")
                return 

        except ValueError:
            print("Error, la opcion que ingresaste debe ser entre 1 - 6")

def copias_genero(albumes, catalogo, genero):
    total = 0
    while True:
        copias = input("Ingrese genero a consultar: ").strip().lower()

        if copias == albumes ['genero']:
            print(f"El total de copias disponibles es de: {copias}")
        else:
            print("No se a encontrado")



def busqueda_precio(albumes, catalogo, p_min, p_max):
    while True:
        try:
            p_min = int(input("Ingrese el precio minimo: "))

            if p_min <= 0:
                print("El precio debe ser mayor o igual a cero y menor o igual al precio maximo")
            else:
                break

        except ValueError:
            print("Debe ingresar valores enteros")


    while True:
        try:
            p_max = int(input("Ingrese el precio maximo: "))

            if p_max <= 0:
                print("El precio debe ser mayor o igual a cero y menor o igual al precio maximo")
            else:
                break
    
        except ValueError:
            print("Debe ingresar valores enteros")


#def busca_codigo(diccionario, codigo):


#def actualizar_precio(catalogo, codigo, nuevo_precio):

