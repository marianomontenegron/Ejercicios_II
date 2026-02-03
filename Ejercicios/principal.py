from Ejercicios.Formulas.Ejercicio_1 import ejercicio_1
import Ejercicios.Formulas.Ejercicio_2 as fn
from Ejercicios.Conversiones.Ejercicio_3 import ejercicio_3
import Ejercicios.Conversiones.Ejercicio_4 as fd
from Ejercicios.Conversiones.ejercicio_5 import ejercicio_5
import Ejercicios.Formulas.Ejercicio_6 as fc
from Ejercicios.Series.Ejercicio_7 import ejercicio_7
import Ejercicios.Series.Ejercicio_8 as fm
from Ejercicios.Series.Ejercicio_9 import ejercicio_9
import Ejercicios.Series.Ejercicio_10 as fl
from Ejercicios.Series.Ejercicio_11 import ejercicio_11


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
                ejercicio_1()
            case 2:
                fn.ejercicio_2()
            case 3:
                ejercicio_3()
            case 4:
                fd.ejercicio_4()
            case 5:
                ejercicio_5
            case 6:
                fc.ejercicio_6() 
            case 7:
                ejercicio_7()
            case 8:
                fm.ejercicio_8()
            case 9:
                ejercicio_9()
            case 10:
                fl.ejercicio_10()
            case 11:
                ejercicio_11()
            case 12:   
                break
            case _:
                print("Opción no válida")