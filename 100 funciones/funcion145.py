def alternar_mayusculas(lista):
    return [x.upper() if i % 2 == 0 else x.lower() for i, x in enumerate(lista)]