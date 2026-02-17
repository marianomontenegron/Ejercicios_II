class Ejercicio9():
    def __init__(self):
        self.c = 0
        self.int = 0
        self.n = 0

    def leerDatos(self):
        self.c = int(input("Ingresa la cantidad: "))
        self.int = int(input("Ingresa el interés anual: "))
        self.n = int(input("Ingresa el número de años: "))

    def realizarCalculo(self):
        for i in range(self.n):
            vf = self.c*(1+self.int/100)
            print(f"El capital obtenido en la inversion es: {vf}")