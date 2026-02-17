class Ejercicio8():
    def __init__(self):
        self.A = 0

    def leerDatos(self):
        self.A = int(input("Ingresa la palabra: "))

    def mostrarresultado(self):
        for i in range(1,self.A+1,2):
            print(i, end = ",")