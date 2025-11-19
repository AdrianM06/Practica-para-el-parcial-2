# Búsqueda Binaria

from prac_orden import seleccion

def busq_bin(lista, valor):
    izq = 0
    der = len(lista) - 1
    while izq <= der:
        med = (izq + der) // 2
        if valor == lista[med]:
            return med
        elif valor > lista[med + 1]:
            izq = med + 1
        else:
            der = med - 1
    return -1

lista = [64, 34, 25, 12, 22, 11, 90]
print(f"La lista desordenada es: {lista}")
print(f"La lista ordenada es: {seleccion(lista)}")
valor = int(input("Ingrese el valor que desea buscar:\n--> "))
print(busq_bin(lista, valor))
