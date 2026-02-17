class Ejercicio7():
    def __init__(self):
        self.A = 0
        
    def leerDatos(self):
        self.A = input("Ingresa la palabra: ")
        
    def mostrarresultado(self):
        for i in range(10):
            print(self.A)