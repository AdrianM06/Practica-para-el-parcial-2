
""" def sumatoria(n):
    if n == 1:
        return 1
    return n + sumatoria(n-1)

n = int(input("Escribre un número entero positivo mayor que 0 para sumarlo entre sus núms anteriores:\n--> "))

sumatoria(n) """

""" def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
    
print(fibonacci(8)) """

def mayor_que_7(lista):
    if lista == []:
        return []
    elif int(lista[0]) > 7:
        return [lista[0]] + mayor_que_7(lista[1:])
    else:
        return mayor_que_7(lista[1:])

lista = input("Ingrese una serie de números separados por comas:\n--> ")
lista = lista.split(",")
lista = list(lista)
print(mayor_que_7(lista))