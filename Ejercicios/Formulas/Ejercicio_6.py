import math
class Ejercicio6():
    def __init__(self):
        self.num1 = 0
        self.num2 = 0
        self.D = 0
    
    def leerDatos(self):
        self.num1 = int(input("Ingresa primer valor: "))
        self.num2 = int(input("Ingresa segundo valor: "))

    def realizarCalculo(self):
        if self.num1 <0:
            self.num1 = self.num1*-1
        if self.num2 <0:
            self.num2 = self.num2*-1
        self.D = (self.num1)+(self.um2)

    def mostrarresultado(self):
        print(f"La distancia es = {self.D}")