def contar_minusculas(texto):
    return sum(1 for c in texto if c.islower())