class Ejercicio10():
    def __init__(self):
        self.num = 0

    def leerDatos(self):
        self.num = int(input("Ingresa el valor: "))

    def realizarCalculo(self):
        for i in range (self.num):
            for j in range(i+1):
                print(0,end = "")
        print()