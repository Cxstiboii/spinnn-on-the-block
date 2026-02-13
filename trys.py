def agregar_una_vez(lista, el):
    try:
        if el in lista:
            raise ValueError(f"Error: Imposible añadir elementos duplicados => {el}")
        else:
            lista.append(el)
    except ValueError as e:
        print(e)

mi_lista = [1, 2, 3, 4]

agregar_una_vez(mi_lista, 5)       
agregar_una_vez(mi_lista, 2)   
agregar_una_vez(mi_lista, "A")

print("Resultado final:", mi_lista)