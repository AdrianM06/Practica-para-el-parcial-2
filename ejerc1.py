
def sumatoria(n):
    if n == 1:
        return 1
    return n + sumatoria(n-1)

n = int(input("Escribre un número entero positivo mayor que 0 para sumarlo entre sus núms anteriores:\n--> "))

sumatoria(n)