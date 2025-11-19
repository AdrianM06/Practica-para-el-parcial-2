#Seleccion sort

def seleccion(lista):
    for i in range(len(lista)):
        min_idx = i
        for j in range(i+1, len(lista)):
            if lista[min_idx] > lista[j]:
                min_idx = j
        lista[i], lista[min_idx] = lista[min_idx], lista[i]
    
    return lista

lista = [64, 34, 25, 12, 22, 11, 90]
print(f"La lista desordenada es: {lista}")
print(f"La lista ordenada es: {seleccion(lista)}")
