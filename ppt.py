import random


def crearObjeto():
    opciones = ["PIEDRA", "PAPEL", "TIJERA"]
    return random.choice(opciones)

def definirGanador(objeto_maquina, eleccion_jugador):
    nombres = {"1": "PIEDRA", "2": "PAPEL", "3": "TIJERA"}
    objeto_jugador = nombres.get(eleccion_jugador)

    print(f"\nComputadora eligió: {objeto_maquina}")
    print(f"Tú elegiste: {objeto_jugador}")


    if objeto_jugador == objeto_maquina:
        return 'Hay empate'
    victorias = {
        'PIEDRA' : 'TIJERA',
        'TIJERA' : 'PAPEL',
        'PAPEL' : 'PIEDRA'}
    if victorias[objeto_jugador] == objeto_maquina:
        return 'Ganas tu'
    else:
        return 'Gana la computadora'

menu = """
1. Piedra
2. Papel
3. Tijera
Seleccione un número: """

usuario = input(menu)

if usuario in ["1", "2", "3"]:
    pc = crearObjeto()
    resultado = definirGanador(pc, usuario)
    print(resultado)
else:
    print("Opción no válida. Por favor selecciona 1, 2 o 3.")


