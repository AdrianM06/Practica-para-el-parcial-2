#Lista de números, rango hasta n
""" 
def rango_hasta_n(n):
    if n == 0:
        return [0]
    else:
        lista_parcial = rango_hasta_n(n-1)
        lista_final = lista_parcial + [n]
    return lista_final

print(rango_hasta_n(5)) """

#Lista de números, rango desde/hasta

""" def rango_desde_hasta(min,max):
    if min == max:
        return [max]
    else:
        lista_parcial = rango_desde_hasta(min+1, max)
        lista_final = [min] + lista_parcial
    return lista_final

print(rango_desde_hasta(5,10)) """

#número, suma hasta n

""" def suma_hasta_n(n):
    if n == 0:
        return n
    return n + suma_hasta_n(n-1)

print(suma_hasta_n(5)) """

# remover de lista, lista

""" def remover_de_lista(lista,n):
    if lista == []:
        return []
    elif lista[0] == n:
        return remover_de_lista(lista[1:], n)
    else:
        return [lista[0]] + remover_de_lista(lista[1:],n)
    
print(remover_de_lista([1,2,3,1,6,7,1,9,1], 1)) """

#aparear lista/ unalista / otra

""" def aparear_lista(una_lista, otra):
    if una_lista == [] or otra == []:
        return []
    lista_parcial = [(una_lista[0], otra[0])]
    lista_siguiente = (aparear_lista(una_lista[1:], otra[1:]))
    lista_final = lista_parcial + lista_siguiente
    return lista_final

print(aparear_lista([1,2,3], ['a','b','c'])) """
