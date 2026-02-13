import calculadora

def menu():
    while True:
        print("\n--- MENÚ CALCULADORA ---")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Operación (Personalizada)")
        print("6. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "6":
            print("Saliendo del programa... ¡Hasta luego!")
            break

        try:
            if opcion in ["1", "3"]:
                nums = input("Ingrese los números separados por espacio: ").split()
                nums = [float(n) for n in nums]
                if opcion == "1":
                    print(f"Resultado: {calculadora.sumar(*nums)}")
                else:
                    print(f"Resultado: {calculadora.multiplicar(*nums)}")

            elif opcion in ["2", "4"]:
                n1 = float(input("Primer número: "))
                n2 = float(input("Segundo número: "))
                if opcion == "2":
                    print(f"Resultado: {calculadora.restar(n1, n2)}")
                else:
                    print(f"Resultado: {calculadora.dividir(n1, n2)}")

            elif opcion == "5":
                n1 = float(input("Primer número: "))
                op = input("Operador (+, -, *, /): ")
                n2 = float(input("Segundo número: "))
                print(f"Resultado: {calculadora.operacion(n1, op, n2)}")
            
            else:
                print("Opción no válida, intente de nuevo.")
        
        except ValueError:
            print("Error: Por favor, ingrese solo números válidos.")

if __name__ == "__main__":
    menu()