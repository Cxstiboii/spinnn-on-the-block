def sumar(*args):
    try:
        return sum(args)
    except TypeError:
        return "Error: Todos los argumentos deben ser numéricos."