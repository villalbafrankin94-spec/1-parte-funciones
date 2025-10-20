def contar_mayusculas(texto):
    return sum(1 for c in texto if c.isupper())
