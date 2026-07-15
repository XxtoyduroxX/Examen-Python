peliculas = {
'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español',
False],
'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles',
False]
}


cartelera = {
'P101': [5990, 40],
'P102': [7990, 0],
'P103': [4990, 25],
'P104': [6990, 12],
'P105': [8990, 8],
'P106': [7490, 3]
}

def mostrar_menu():
    print("""========== MENÚ PRINCIPAL ==========
1. Cupos por género
2. Búsqueda de películas por rango de precio
3. Actualizar precio de película
4. Agregar película
5. Eliminar película
6. Salir
=====================================""")
    
def leer_opcion():
    while True:
        try:
            opcion=int(input("Ingrese una opcion entre 1-6: "))
            if 1 <=opcion<= 6:
                return opcion
            print("Error, Debe seleccionar una opción válida.")
        except:
            print("Error, debe ingresar un numero.")


def validar_codigo(valor):
    if len(valor.strip())!=0:
        return True
    return False

def validar_titulo(valor):
    if len(valor.strip())==0:
        return False
    return True

def validar_genero(valor):
    if len(valor.strip())==0:
        return False
    return True

def validar_duracio_min(valor):
    if int(valor)>0:
        return True
    return False

def validar_clasificacion(valor):
    if valor.upper()== ("A","B","C"):
        return True
    return False

def validar_idioma(valor):
    if len(valor.strip())==0:
        return False
    return True

def validar_es_3d(valor):
    if valor.lower()=="s":
        return True
    elif valor.lower()=="n":
        return False

def validar_precio(valor):
    if int(valor)>0:
        return True
    return False

def validar_cupos(valor):
    if int(valor)>=0:
        return True
    return False




def buscar_codigo(cartelera,codigo):
    for k in cartelera:
        if k==codigo:
            return True
    return False


def actualizar_precio(codigo, nuevo_precio):
    if buscar_codigo(cartelera,codigo):
        cartelera[codigo][0]=int(nuevo_precio)
        return True
    return False
            

def busqueda_precio(p_min,p_max):
    for v in cartelera.values():
        if p_min<= v[0]<=p_max:
            return True
    return False


def cupos_genero(genero):
    acumulador=0
    for v in peliculas.values():
        if v[1]==genero:
            buscar_codigo(cartelera,genero)
            acumulador+= 1
    

        
def eliminar_pelicula(peliculas,cartelera,codigo):
    if buscar_codigo(peliculas,codigo):
        peliculas.pop(codigo)
        cartelera.pop(codigo)
        return True
    return False
        



def agregar_pelicula(codigo,titulo,genero,duracion,clasificacion,idioma,si_es_3d,precio,cupos,peliculas,cartelera):
    for k in peliculas:
        if codigo==codigo:
            return False
        peliculas[codigo]=[titulo,genero,duracion,clasificacion,idioma,si_es_3d]
        cartelera[codigo]=[precio,cupos]
        return True
    return False

while True:
    mostrar_menu()
    opcion=leer_opcion()
    if opcion==1:
        while True:
            genero= input("Ingrese género a consultar:") 
            if validar_genero(genero):    #falta
                break
            print("Error, no debe estar vacio o con solo espacios en blanco.")

    elif opcion==2:
        p_min=input("Ingrese precio mínimo: ")
        p_max=input("Ingrese precio máximo:")
        busqueda_precio(p_min,p_max)                                      #falta
    elif opcion==3:
        while True:
            codigo= input("Ingrese código de película: ")
            nuevo_precio= input("Ingrese nuevo precio: ")
            if actualizar_precio(codigo,nuevo_precio):
                print("Precio actualizado")
            else:
                print("El código no existe")
            
            actualizar=input("¿Desea actualizar otro precio (s/n)?:")
            if actualizar=="n":
                break

        
    elif opcion==4:
        while True:
            codigo_a_agregar= input("Ingrese el codigo de la pelicula:")
            if validar_codigo(codigo_a_agregar) and codigo_a_agregar not in peliculas:
                break
            print("Error, no debe estar vacio o con solo espacios en blanco. ")

        while True:
            titulo= input("Ingrese título: ")
            if validar_titulo(titulo):
                break
            print("Error, no debe estar vacio o con solo espacios en blanco.")
        while True:
            genero= input("Ingrese género: ")
            if validar_genero(genero):
                break
            print("Error, no debe estar vacio o con solo espacios en blanco.")
        while True:
            duracion= input("Ingrese duración (minutos): ")
            if validar_duracio_min(duracion):
                break
            print("Error, debe ser un numero mayor a 0")
        while True:
            clasificacion= input("Ingrese clasificación: ")
            if validar_clasificacion(clasificacion):
                break
            print("Error, debe ser una clasificacion A, B o C.")
        while True:
            idioma= input("Ingrese idioma: ")
            if validar_idioma(idioma):
                break
            print("Error, no debe estar vacio o con solo espacios en blanco.")
        while True:
            es_3d= input("¿Es 3D? (s/n): ")
            if validar_es_3d(es_3d):
                break
            print("Error, debe ingresar s=si o n=no")
        while True:
            precio= input("Ingrese precio: ")
            if validar_precio(precio):
                break
            print("Error, debe ingresar un numero mayor que 0")
        while True:
            cupos= input("Ingrese cupos: ")
            if validar_cupos(cupos):
                break
            print("Error, debe ingresar un numero mayor o igual que 0.")

        if agregar_pelicula(codigo,titulo,genero,duracion,clasificacion,idioma,es_3d,precio,cupos,peliculas, cartelera):
            print("Película agregada")
        print("este codigo ya esta registrado.")

    elif opcion==5:
        codigo_a_eliminar=input("Ingrese el codigo de la pelicula que quiere eliminar:")
        if eliminar_pelicula(peliculas,cartelera,codigo_a_eliminar):
            print("Película eliminada")
        print("El código no existe")
        
    elif opcion==6:
        print("Programa finalizado")
        break