def ejercicio_9():
    c = int(input("Ingresa la cantidad: "))
    i = int(input("Ingresa el interés anual: "))
    n = int(input("Ingresa el número de años: "))
    for i in range(n):
        vf = c*(1+i/100)
        print(f"El capital obtenido en la inversion es: {vf}")