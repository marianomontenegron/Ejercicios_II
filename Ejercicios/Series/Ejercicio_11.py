class Ejercicio11():
    def __init__(self):
        self.n = 0
        self.a = 0
        self.b = 0

    def leerDatos(self):
        self.n = int(input("Ingresa tu valor: "))
        self.a = 0
        self.b = 1

        print(self.a,self.b, end = " ")
        
    def realizarCalculo(self):
        for i in range(1,self.n):
            self.c = self.a+self.b
            print(self.c,end = " ")
            self.a = self.b
            self.b = self.c