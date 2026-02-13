
# Ejercicio 1
lista = []
cantidad_elementos = int(input("Cuantos elementos desea ingresar a la lista? "))

for i in range(cantidad_elementos):
        lista.append(int(input(f"Ingrese el valor a la lista que almacenara la lista en el indice {i}: ")))

lista.reverse()
print(lista)

