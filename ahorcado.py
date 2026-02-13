import random

def generarPalabrasAleatorias():
    lista_palabras = ["lenguaje","python","computador", "telefono", "desarrollo", "analisis", ""]

    palabra_aleatoria = random.choice(lista_palabras)
    return palabra_aleatoria
