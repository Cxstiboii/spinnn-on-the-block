def sumar(*args):
    try:
        return sum(args)
    except TypeError:
        return "Error: Todos los argumentos deben ser números."

def restar(num1, num2):
    try:
        return num1 - num2
    except TypeError:
        return "Error: Ingrese valores numéricos."

def multiplicar(*args):
    try:
        resultado = 1
        for n in args:
            resultado *= n
        return resultado
    except TypeError:
        return "Error: Todos los argumentos deben ser números."

def dividir(num1, num2):
    try:
        return num1 / num2
    except ZeroDivisionError:
        return "Error: No se puede dividir entre cero."
    except TypeError:
        return "Error: Ingrese valores numéricos."

def operacion(num1, oper, num2):
    try:
        if oper == "+": return sumar(num1, num2)
        elif oper == "-": return restar(num1, num2)
        elif oper == "*": return multiplicar(num1, num2)
        elif oper == "/": return dividir(num1, num2)
        else: return "Operador no válido."
    except Exception as e:
        return f"Error inesperado: {e}"