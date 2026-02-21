def validar_producto(Frutas: str="",tipos_frutas: bool = False, Lacteos: str = "", 
                     Verduras: str ="", Bedidas: str="",
                     Cantidad: int= 0, Multi: float= False):
    print("Validando producto")



#Clase
def Menu()-> None:
    print("--------Menu Principal---------")
    print("ingrese un tipo de producto")
    menu_productos()
    opcion_productos = input("Seleccione una opcion (1-6);")
    producto_nombre = retornar_productos(opcion_productos)
    print("Producto seleccionado", producto_nombre)
    Frutas_nombre =None
    Verduras_nombre =None
    Lacteos_nombre =None
    Bebidas_nombre =None
    if opcion_productos == '1':
        cantidad_de_frutas = int(input ("¿Cuantas frutas desea?"))
        tipos_frutas = []
        for i in range(cantidad_de_frutas):
            menu_Frutas()
            opcion_Frutas = input("Seleccione una opcion (1-3)")
            Frutas_nombre = retornar_frutas(opcion_Frutas)
            print(f"Frutas seleccionadas {i+1}:", Frutas_nombre)
            if Frutas_nombre:
                if opcion_Frutas == '1':
                    Cantidad = int(input("Cuantas Fresas desea "))
                    Multi=Cantidad*15
                    print("El precio total es: ", Multi)
                else:    
                    if opcion_Frutas == '2':
                        Cantidad = int(input("Cuantas Manzanas desea "))
                        Multi=Cantidad*51
                        print("El precio total es: ", Multi)
                    else:    
                        if opcion_Frutas == '3':
                            Cantidad = int(input("Cuantas Naranjas desea "))
                            Multi=Cantidad*5
                            print("El precio total es: ", Multi)
                        else:
                            print("Opcion No disponible")    
            else:
                print("Opcion No disponible") 
    else:
        if opcion_productos == '2':
            cantidad_de_verduras = int(input ("¿Cuantas verduras desea?"))
            tipos_verduras = []
            for i in range(cantidad_de_verduras):
                menu_verduras()
                opcion_verduras = input("Seleccione una opcion (1-3)")
                Verduras_nombre = retornar_verduras(opcion_verduras)
                print(f"Verduras seleccionadas {i+1}:", Verduras_nombre)
                if Verduras_nombre:
                    if opcion_verduras == '1':
                        Cantidad = int(input("Cuantos Aguacates desea "))
                        Multi=Cantidad*5
                        print("El precio total es: ", Multi)
                    else:    
                        if opcion_verduras == '2':
                            Cantidad = int(input("Cuantos Tomates desea "))
                            Multi=Cantidad*5
                            print("El precio total es: ", Multi)
                        else:    
                            if opcion_verduras == '3':
                                Cantidad = int(input("Cuantas Cebollas desea "))
                                Multi=Cantidad*5
                                print("El precio total es: ", Multi)
                            else:
                                print("Opcion No disponible")    
                else:
                    print("Opcion No disponible") 
        else:
            if opcion_productos == '3':
                cantidad_de_Lacteos = int(input ("¿Cuantos Lacteos desea?"))
                tipos_Lacteos = []
                for i in range(cantidad_de_Lacteos):
                    menu_Lacteos()
                    opcion_Lacteos = input("Seleccione una opcion (1-3)")
                    Lacteos_nombre = retornar_Lacteos(opcion_Lacteos)
                    print(f"Lacteos seleccionadas {i+1}:", Lacteos_nombre)
                    if Lacteos_nombre:
                        if opcion_Lacteos == '1':
                            Cantidad = int(input("Cuantos vasos de Leche desea "))
                            Multi=Cantidad*10
                            print("El precio total es: ", Multi)
                        else:    
                            if opcion_Lacteos == '2':
                                Cantidad = int(input("Cuantos Quesos desea "))
                                Multi=Cantidad*18
                                print("El precio total es: ", Multi)
                            else:    
                                if opcion_Lacteos == '3':
                                    Cantidad = int(input("Cuantos vasos de Crema desea "))
                                    Multi=Cantidad*11
                                    print("El precio total es: ", Multi)
                                else:
                                    print("Opcion No disponible")    
                    else:
                        print("Opcion No disponible") 
            else:
                if opcion_productos == '4':
                    cantidad_de_Bebidas = int(input ("¿Cuantos Bebidas desea?"))
                    tipos_Bebidas = []
                    for i in range(cantidad_de_Bebidas):
                        menu_Bebidas()
                        opcion_Bebidas = input("Seleccione una opcion (1-3)")
                        Bebidas_nombre = retornar_Bebidas(opcion_Bebidas)
                        print(f"Bebidas seleccionadas {i+1}:", Bebidas_nombre)
                        if Bebidas_nombre:
                            if opcion_Bebidas == '1':
                                Cantidad = int(input("Cuantos litros de Agua desea "))
                                Multi=Cantidad*10
                                print("El precio total es: ", Multi)
                            else:    
                                if opcion_Bebidas == '2':
                                    Cantidad = int(input("Cuantos Litros de Gaseosa desea "))
                                    Multi=Cantidad*18
                                    print("El precio total es: ", Multi)
                                else:    
                                    if opcion_Bebidas == '3':
                                        Cantidad = int(input("Cuantos litros de Cerveza desea "))
                                        Multi=Cantidad*20
                                        print("El precio total es: ", Multi)
                                    else:
                                        print("Opcion No disponible")    
                        else:
                            print("Opcion No disponible")                                            
                    
            
    
    
   
     
def menu_productos()->None:
    print("1. Frutas")
    print("2. Verduras")
    print("3. Lacteos")
    print("4. Bebidas")

def retornar_productos(opcion_productos: str) -> str:
    productos_dict={
        "1":"Frutas",
        "2":"Verduras",
        "3":"Lacteos"
    }
    return productos_dict.get(opcion_productos, "Opcion Invalida")


def menu_Frutas()->None:
    print("1. Fresa : Docena - Q15.00")
    print("2. Mazana :  Q5.00")
    print("3. Naranjas : Q5.00")
def retornar_frutas(opcion_frutas: str) -> str:
    frutas_dict={
        "1":"Fresa",
        "2":"Manzanas",
        "3":"Naranjas"
    }
    return frutas_dict.get(opcion_frutas, "Opcion Invalida")

def menu_verduras()->None:
    print("1. Aguacate : Q5.00")
    print("2. Tomate :  Q5.00")
    print("3. Cebollas : Q5.00")
def retornar_verduras(opcion_verduras: str) -> str:
    verduras_dict={
        "1":"Aguacate",
        "2":"Tomate",
        "3":"Cebollas"
    }
    return verduras_dict.get(opcion_verduras, "Opcion Invalida")

def menu_Lacteos()->None:
    print("1. Leche : Q10.00")
    print("2. Queso :  Q18.00")
    print("3. Crema : Q11.00")
def retornar_Lacteos(opcion_Lacteos: str) -> str:
    Lacteos_dict={
        "1":"Leche",
        "2":"Queso",
        "3":"Crema"
    }
    return Lacteos_dict.get(opcion_Lacteos, "Opcion Invalida")

def menu_Bebidas()->None:
    print("1. Agua : Q10.00 X Litro")
    print("2. Gaseosas :  Q18.00 X Litro")
    print("3. Cervezas : Q20.00 X Litro")
def retornar_Bebidas(opcion_Bebidas: str) -> str:
    Bebidas_dict={
        "1":"Agua",
        "2":"Gaseosas",
        "3":"Cervezas"
    }
    return Bebidas_dict.get(opcion_Bebidas, "Opcion Invalida")




Menu()