class Ejercicio4():
    def __init__(self):
        self.F = 0
        self.C = 0
        
    def leerDatos(self):
        self.F = int(input("Ingresa los grados Farenheit: "))
    
    def realizarCalculo(self):
        self.C = (self.F-32)*5/9

    def mostrarresultado(self):     
        print("°C = ",round(self.C,2))