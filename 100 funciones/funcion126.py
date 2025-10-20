def dividir_en_pares(lista):
    return [(lista[i], lista[i+1]) for i in range(0, len(lista)-1, 2)]