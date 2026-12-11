herramientas = {
    'H001':['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
    'H002':['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
    'H003':['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
    'H004':['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
    'H005':['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
    'H006':['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True],
}

bodega = {
    'H001':[89990,8],
    'H002':[12990,15],
    'H003':[149990,3],
    'H004':[199990,0],
    'H005':[34990,6],
    'H006':[79990,4],
}

def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("====================================")

def leer_opcion():
    try:
        opcion = int(input("Ingrese una opción: "))
        if opcion > 7 and opcion < 0:
            print("Debe seleccionar una opción válida")
    except ValueError:
        print("Error: Debe ingresar un número entero válido para elegir una opción.")
    else:
        return opcion
    
#for items key value

debug = "electrica"
for i in herramientas:
    if i == debug:
        print("hola")

def unidades_categoria(herramientas, bodega, categoria):
    for i in herramientas:
        if i == categoria:
            print("hola")

# while True:
#     mostrar_menu()
#     opcion = leer_opcion()
#     try:
#         if opcion == 1:
#             categoria = input("Ingrese la categoría: ")
#             unidades_categoria(herramientas,bodega,categoria)
#         elif opcion == 2:
#             print("2")
#         elif opcion == 3:
#             print("3")
#         elif opcion == 4:
#             print("4")
#         elif opcion == 5:
#             print("5")
#         elif opcion == 6:
#             print("Programa finalizado.")
#             break
#         else:
#             print("Debe seleccionar una opción válida")

#     except ValueError:
#         print("Error: Debe ingresar un número entero válido para elegir una opción.")
#         break

