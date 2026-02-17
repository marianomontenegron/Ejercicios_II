from Ejercicios.Formulas.Ejercicio_1 import Ejercicio1
from Ejercicios.Formulas.Ejercicio_2 import Ejercicio2
from Ejercicios.Conversiones.Ejercicio_3 import Ejercicio3
from Ejercicios.Conversiones.Ejercicio_4 import Ejercicio4
from Ejercicios.Conversiones.ejercicio_5 import Ejercicio5
from Ejercicios.Formulas.Ejercicio_6 import Ejercicio6
from Ejercicios.Series.Ejercicio_7 import Ejercicio7
from Ejercicios.Series.Ejercicio_8 import Ejercicio8
from Ejercicios.Series.Ejercicio_9 import Ejercicio9
from Ejercicios.Series.Ejercicio_10 import Ejercicio10
from Ejercicios.Series.Ejercicio_11 import Ejercicio11


def menu_principal():
    while True:
        print("Menu principal")
        print("1.- Ejercicio 1")
        print("2.- Ejercicio 2")
        print("3.- Ejercicio 3")
        print("4.- Ejercicio 4")
        print("5.- Ejercicio 5")
        print("6.- Ejercicio 6")
        print("7.- Ejercicio 7")
        print("8.- Ejercicio 8")
        print("9.- Ejercicio 9")
        print("10.- Ejercicio 10")
        print("11.- Ejercicio 11")
        print("12.- Salir")

        op = int(input("Elija opción: "))
        match(op):
            case 1:
                #ejercicio_1()
                test = Ejercicio1()
                test.leerDatos()
                test.realizarCalculo()
                test.mostrarresultado()

            case 2:
                #ejercicio_2()
                test = Ejercicio2()
                test.leerDatos()
                test.realizarCalculo()
                test.mostrarresultado()

            case 3:
                #ejercicio_3()
                test = Ejercicio3()
                test.leerDatos()
                test.realizarCalculo()
                test.mostrarresultado()

            case 4:
                #ejercicio_4()
                test = Ejercicio4()
                test.leerDatos()
                test.realizarCalculo()
                test.mostrarresultado()

            case 5:
                #ejercicio_5()
                test = Ejercicio5()
                test.leerDatos()
                test.realizarCalculo()
                test.mostrarresultado()

            case 6:
                #ejercicio_6()
                test = Ejercicio6()
                test.leerDatos()
                test.realizarCalculo()
                test.mostrarresultado()
            case 7:
                #ejercicio_7()
                test = Ejercicio7()
                test.leerDatos()
                test.mostrarresultado()
            case 8:
                #ejercicio_8()
                test = Ejercicio8()
                test.leerDatos()
                test.mostrarresultado()
            case 9:
                #ejercicio_9()
                test = Ejercicio9()
                test.leerDatos()
                test.realizarCalculo()
            case 10:
                #ejercicio_10()
                test = Ejercicio10()
                test.leerDatos()
                test.realizarCalculo()
            case 11:
                #ejercicio_11()
                test = Ejercicio11()
                test.leerDatos()
                test.realizarCalculo()
            case 12:   
                break
            case _:
                print("Opción no válida")