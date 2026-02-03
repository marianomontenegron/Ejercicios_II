def ejercicio_6():
    import math

    num1 = int(input("Ingresa primer valor: "))
    num2 = int(input("Ingresa segundo valor: "))
    if num1 <0:
        num1 = num1*-1
    if num2 <0:
        num2 = num2*-1
    D = (num1)+(num2)
    print(f"La distancia es = {D}")