def ejercicio_11():
    n = int(input("Ingresa tu valor: "))
    a = 0
    b = 1

    print(a,b, end = " ")

    for i in range(1,n):
        c = a+b
        print(c,end = " ")
        a = b
        b = c