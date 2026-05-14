products = [
    {"store":"Adidas",
     "size":"M",
     "price":250.00,
     "color":"blanco",
     "style":"oversize",
     "active": True
    }
]
limit_regs = int(input("cuantas prendas desea agregar?"))
for  cicle in range(limit_regs):
    print(f"\n---ingreso de prendas #{cicle + 1}---")

    new_store = input("Ingrese el nueva prenda: ")
    new_size = input("Ingrese el tamaño de la prenda: ")
    new_price = float(input("Ingrese el precio de la prenda: "))
    new_color = input("Ingrese el color de la prenda: ")
    new_style = input("Ingrese el estilo de la prenda: ")

    if(new_price < 125 or new_price > 350):
        print("precio de articulo no aplica...")
    else:
        products.append({
            "store":new_store,
            "size":new_size,
            "price":new_price,
            "color":new_color,
            "style":new_style
        })
        print("datos guardados exitosamente...")
print("\nLista DE JUEGOS: \n")
for reg_position in products:
    position = products.index(reg_position)
    print("\nposicion del registro:", position)
    print("\n:nombre de la prenda", reg_position["store"])
    print("\n:tamaño de la prenda", reg_position["size"] )
    print("\n:precio de la prenda", reg_position["price"] )
    print("\n:color de la prenda", reg_position["color"] )
    print("\n:estilo de la prenda", reg_position["style"] )

print(products)

print("busqueda de registros:")
search_name = input("Ingrese el nombre de la prenda: ")
flag = False
for lenght_position in range(len(products)):
    if(products[lenght_position]["store"] == search_name):
        print("nombre encontrado - mostrado resultados...")
        flag = True
        print(products[lenght_products])
    if flag == False:
        print("Nombre no encontrado")

    # 4 - UPDATE - ACTUALIZACIÓN DE REGISTROS COMPLETOS
    print("\nActualización de datos\n")
    update_name = input("Ingrese el nombre de marca de prenda a actualizar: ")
    flag_update = False
    for position in range(len(products)):
        if products[position]["store"] == update_name:
            flag_update = True
            print("Registro encontrado...")
            print(products[position])
            # Reemplazo de datos
            replace_store = input("Ingrese el nombre de marca de prenda a reemplazar: ")
            replace_size = input("Ingrese el tamaño de la prenda a reemplazar: ")
            replace_price = float(input("Ingrese precio de la prenda a reemplazar: "))
            replace_color = input("Ingrese el color de la prenda a reemplazar: ")
            replace_style = input("Ingrese estilo de la prenda a reemplazar: ")
            # Actualización de posiciones en el arreglo
            products[position]["store"] = replace_store
            products[position]["size"] = replace_size
            products[position]["price"] = replace_price
            products[position]["color"] = replace_color
            products[position]["style"] = replace_style
            print("Registro actualizado correctamente")
        # Caso de error, o caso de no existir el registro
    if flag_update == False:
        print("Registro no encontrado")

    # 5 DELETE LÓGICA - ELIMINAR REGISTROS
    print("\nEliminacion de registros logicamente\n")
    delete_store = input("Ingrese el nombre de la marca de prenda a eliminar: ")
    delete_flag = False
    for position in range(len(products)):
        if products[position]["store"] == delete_store:
            delete_flag = True
            print("Registro encontrado...")
            # Eliminación lógica
            products[position]["active"] = False
            print("Registro eliminado correctamente...")
    # ERROR - EN CASO DE QUE LA FLAG NO SE MARQUE ACTIVA
    if delete_flag == False:
        print("Registro no se encuentra")

    # MOSTRAR DATOS FINALES
    # MARCAR POSICIONES LOGICAS DE REGISTROS
    print("\nLista final de datos\n")
    for reg_position in products:
        print("\nPosicion de registro: ", reg_position)





