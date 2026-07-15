peliculas = {}
cartelera = {}

def validar_codigo(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_titulo(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_genero(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_duracion_min(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_clasificacion(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_idioma(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_es_3d(valor):
    if len(valor.strip())==0:
        return False
    return True
def validar_precio(valor):
    try:
        precio = float(valor)
        if precio >=0:
            return True
        return False
    except:
        return False
def validar_cupos(valor):
    try:
        cupos = int(valor)
        if cupos >=0:
            return True
        return False
    except:
        return False
    
def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opcion (1-6): "))
            if 1<=opcion<=6:
                return opcion
            print("Error! Ingrese una opcion valida (1-6).")
        except:
            print("Error! Ingrese un numero entero.")

def buscar_pelicula(codigo,diccionario):
    for k in diccionario:
        if k==codigo:
            return True
    return False

def cupos_genero(genero):
    contador = 0
    for k,v in peliculas:
        if k==cupos:
            v[1]=genero
            contador +=1
    if contador==0:
        print("No hay cupos disponibles")
    else:
        print(f"La cantidad de cupos es {cupos} son {contador}")

def busqueda_precio(p_min,p_max,cartelera):
    buscar_pelicula(p_min,p_max,cartelera)
    if p_max>=0 and p_min>=p_max:
        return True
    return False

def buscar_codigo(codigo,diccionario):
    for k in diccionario.items():
        if k==codigo:
            return True
    return False

def actualizar_precio(codigo):
    if buscar_codigo(codigo,peliculas):
        print("El codigo ya existe.")
        return True
    else:
        return False


def agregar_pelicula(codigo,titulo,genero,duracion,clasificacion,idioma,es_3d,precio,cupos,peliculas,cartelera):
    if buscar_pelicula(codigo,peliculas):
        print("El código ya existe")
        return
    peliculas[codigo]=[titulo,genero,duracion,clasificacion,idioma,es_3d]
    cartelera[codigo]=[precio,cupos]
    print("Película agregada")

def eliminar_pelicula(codigo,cartelera):
    if buscar_codigo.values():
        peliculas.pop(codigo)
        cartelera.pop(codigo)
        return True
    return False

while True:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion==1:
        solicitar_genero = input("Ingrese un genero(por ejemplo: drama, acción o comedia): ")
        if buscar_pelicula(solicitar_genero,peliculas):
            print("Genero aplicado correctamente.")
        else:
            print("Genero no existe.")

    if opcion==2:
        precio_min = input("Ingrse precio minimo: ")
        precio_max = input("Ingrese precio maximo: ")
        if buscar_pelicula(precio_min,precio_max):
            print("Precio colocado.")
        else:
            print("Precio no adecuado.")
    if opcion==3:
        codigo_pelicula = input("Ingrese codigo de la pelicula: ")
        precio_nuevo = input("Ingrese Nuevo precio.")
        buscar_codigo_pelicula(codigo_pelicula,precio_nuevo,peliculas)
    if opcion==4:
        while True:
            codigo = input("Ingrese codigo: ")
            if validar_codigo(codigo):
                break
            print("Codigo incorrecto.")
        while True:
            titulo = input("Ingrese titulo: ")
            if validar_titulo(titulo):
                break
            print("Titulo incorrcto.")
        while True:
            genero = input("Ingrese genero: ")
            if validar_genero(genero):
                break
            print("Genero incorrecto.")
        while True:
            clasificacion = input("Ingrese clasificacion: ")
            if validar_clasificacion(clasificacion):
                break
            print("Clasificacion incorrecta.")
        while True:
            idioma = input("Ingrese idioma: ")
            if validar_idioma(idioma):
                break
            print("Idioma incorrecto.")
        while True:
            es_3d = input("Ingrese si es 3d (s o n): ")
            if validar_es_3d(es_3d):
                break
            print("Su formato es incorrecto.")
        while True:
            precio = input("Ingrese precio: ")
            if validar_precio(precio):
                break
            print("Precio incorrecto.")
        while True:
            cupos = input("Ingrese cupos: ")
            if validar_cupos(cupos):
                break
            print("Cupo incorrecto")
        agregar_pelicula(codigo,titulo,genero,clasificacion,idioma,es_3d,float(precio),int(cupos),peliculas,cartelera)
    if opcion==5:
        buscar_codigo_pelicula = ("Ingrese codigo a buscar: ")
        pelicula_eliminar = input("Ingrese pelicula a eliminar: ")
        if buscar_pelicula(pelicula_eliminar,peliculas):
            print("Pelicula eliminada de forma exitosa.")
        else:
            print("Pelicula no existe.")
    if opcion==6:
        print("Programa finalizado.")
        break