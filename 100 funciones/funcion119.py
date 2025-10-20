def letras_a_posicion(texto):
    return [ord(c.lower()) - 96 for c in texto if c.isalpha()]