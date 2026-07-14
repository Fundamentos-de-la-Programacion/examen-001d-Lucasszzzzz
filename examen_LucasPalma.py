#Leeeeeeeeeeeeeeeeer opcion
def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opcion(1-6): "))
        except ValueError:
            print("Error: La opcion debe ser un numero entero")
            continue
        if 1<= opcion <=6:
            return opcion
        else:
            print("Error: La opcion ingresada debe ser un numero entre 1 y 6")
            continue
        

#MENUUUUUUUUUUUUUUUUUUUUUUUU
def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print ("1. Unidades por categoría")
    print ("2. Búsqueda de prendas por rango de precio")
    print ("3. Actualizar precio de prenda")
    print ("4. Agregar prenda")
    print ("5. Eliminar prenda")
    print ("6. Salir")
    print ("=====================================")
#Opcion 1 Consultar categoria
def unidades_categoria(prendas, codigo, bodega, unidades,):
    total = 0
#Opcion 3 Actualizar precio de prenda


#VALIDACIONEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEESSSSSSSSSSSSSS y AGREGAR 4

def validacion_codigo(codigo):
    return codigo.strip() != ""

def validacion_nombre(nombre):
    return nombre.strip() != ""

def validacion_categoria(categoria):
    return categoria.strip() != ""

def validacion_talla(talla):
    return talla.strip() != ""

def validacion_color(color):
    return color.strip() != ""

def validacion_material(material):
    return material.strip() != ""

def validacion_unisex (unisex):
    return unisex.strip() != ""

def validacion_precio(precio):
    if precio < 0:
        print("El precio debe ser mayor que cero")
    else:
        ("Se ha añadido correctamente el precio")

def validacion_unidades(unidades):
    if unidades <=-1:
        print("Las unidades deben ser mayor o igual a cero")
    else:
        ("Se ha añadido correctamente el precio")



#BUSCAAAAAAAAAAAAAAAAAAAAAAAAAARRRRRRRRRRRRRR
def buscar_codigo(clave,diccionario):
    for clave in diccionario:
         if clave == codigo.upper():
             return True
         return False



#Opcion 2 buscar precio
def buscar_precio(p_min,p_max,prendas,bodega):
    encontradas = []
    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]
        if p_min <= precio <=p_max and unidades!=0:
            nombre = prendas[codigo][0]
            encontradas.append(f"{codigo}---{nombre}")
        encontradas.sort()
        if encontradas:
            print (f"Los productos encontrados dentro de ese rango de precio son: {encontradas}")
        else:
            print("No hay productos encontrados en ese rango de precios")

    

#Opcion 5 Eliminar prenda
def eliminar_prenda(codigo,prenda,bodega):
    prenda= aa
     
    

        

    


#MAIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIN
def main():
    prendas = {
'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False]
 }
    
    bodega = {
        'S001': [7990, 12],
'S002': [19990, 0],
'S003': [29990, 3],
'S004': [24990, 6],
'S005': [17990, 8],
'S006': [14990, 2]
    }
    opcion = 0
    while opcion !=6:
        mostrar_menu()
        opcion= leer_opcion()

        if opcion ==2:
            try:
                p_min= int(input("Ingrese el precio minimo: "))
                p_max= int(input("Ingrese el precio maximo: "))
            except ValueError:
                print("Error: El precio tiene que ser un valor entero")
                continue
            buscar_precio(p_max,p_min, prendas, bodega)
                



        elif opcion == 4:
            codigo = input("ingrese el codigo a añadir: ")
            if not validacion_codigo(codigo):
                print ("ERROR: el codigo no debe estar vacío ni solo ser espacios en blanco, y debe existir ya en los diccionarios")
                continue

            nombre = input("ingrese el nombre a añadir: ")
            if not validacion_nombre(nombre):
                print ("ERROR: el nombre no debe estar vacío ni solo ser espacios en blanco")
                continue

            categoria = input("ingrese la categoria a añadir: ")
            if not validacion_categoria(categoria):
                print ("ERROR: la categoria no debe estar vacío ni solo ser espacios en blanco")
                continue

            talla = input("ingrese la talla a añadir: ")
            if not validacion_talla(talla):
                print ("ERROR: la talla no debe estar vacío ni solo ser espacios en blanco")
                continue

            color = input("ingrese el color a añadir: ")
            if not validacion_color(color):
                print ("ERROR: el color no debe estar vacío ni solo ser espacios en blanco")
                continue

            material = input("ingrese el material a añadir: ")
            if not validacion_material(material):
                print ("ERROR: el nombre no debe estar vacío ni solo ser espacios en blanco")
                continue

            unisex = input("Es unisex (s/n): ").lower()
            if not validacion_material(unisex):
                print ("ERROR: la respuesta debe ser s o n.")
                continue

            precio = int(input("ingrese el precio a añadir: "))
            if not validacion_precio(precio):
                print ("ERROR: el precio debe ser un numero entero mayor o igual a cero")
                continue

            unidades = int(input("ingrese la cantidad de unidades a añadir: "))
            if not validacion_unidades(unidades):
                print ("ERROR: la unidad debe estar ser un numero entero mayor o igual a cero")
                continue
main()
print("Programa finalizado.")


    
    