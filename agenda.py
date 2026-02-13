agenda = {"1013603817":{"Nombre:":"Ricardo","Apellido:":"Munar"}}
print("Ingrese la Opcion que desea.\n 1:Agregar Contacto: \n 2:Buscar Contacto \n 3: Actualizar Contacto: \n 4:Eliminar Contacto: \n 0: salir: ")
rta = int(input())
while rta !=0:
    if rta == 1:
        doc = input("Ingrese el numero de documento: ")
        nombre = input("Ingrese el nombre del contacto: ")
        apellido = input("Ingrese el apellido: ")
        agenda[doc]= {"Nombre":{nombre}, "Apellido":{apellido}}
        print(agenda)
        print("Ingrese la Opcion que desea.\n 1:Agregar Contacto: \n 2:Buscar Contacto \n 3: Actualizar Contacto: \n 4:Eliminar Contacto: \n 0: salir: ")
        rta = int(input())
    elif rta == 2:
        search = input("Ingrese el documento de la persona a buscar: ")
        print(agenda[search])
        print("Ingrese la Opcion que desea.\n 1:Agregar Contacto: \n 2:Buscar Contacto \n 3: Actualizar Contacto: \n 4:Eliminar Contacto: \n 0: salir: ")
        rta = int(input())
    elif rta == 3:
        search = input("Ingrese el documento de la persona a buscar:")
        if search in agenda:
            new_documento = input("Ingrese el nuevo documento: ")
            new_nombre = input("Ingrese un nuevo nombre: ")
            new_apellido = input("Ingrese el apellido: ")
            agenda[new_documento] = agenda.pop(search)
            agenda[new_documento] = {"Nombre:":new_nombre,"Apellido:":new_apellido }
            print(agenda)
            print("Ingrese la Opcion que desea.\n 1:Agregar Contacto: \n 2:Buscar Contacto \n 3: Actualizar Contacto: \n 4:Eliminar Contacto: \n 0: salir: ")
            rta = int(input())
        else:
            print("Este documento no existe")
            print("Ingrese la Opcion que desea.\n 1:Agregar Contacto: \n 2:Buscar Contacto \n 3: Actualizar Contacto: \n 4:Eliminar Contacto: \n 0: salir: ")
            rta = int(input())
    elif rta == 4:
        search = input("Ingrese el documento de la persona a buscar: ")
        if search in agenda:
            del agenda[search]
            print("A sido Eliminado")
            print("Ingrese la Opcion que desea.\n 1:Agregar Contacto: \n 2:Buscar Contacto \n 3: Actualizar Contacto: \n 4:Eliminar Contacto: \n 0: salir: ")
            rta = int(input())
        else:
            print("Este contacto no existe")
            print("Ingrese la Opcion que desea.\n 1:Agregar Contacto: \n 2:Buscar Contacto \n 3: Actualizar Contacto: \n 4:Eliminar Contacto: \n 0: salir: ")
            rta = int(input())
