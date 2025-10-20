def es_palindromo_simple(texto):
    limpio = texto.replace(" ", "").lower()
    return limpio == limpio[::-1]
