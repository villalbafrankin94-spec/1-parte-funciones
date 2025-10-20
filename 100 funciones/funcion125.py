def elementos_duplicados(lista):
    return list(set(x for x in lista if lista.count(x) > 1))