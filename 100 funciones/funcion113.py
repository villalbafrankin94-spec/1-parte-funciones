
def frecuencia_letras(texto):
    conteo = {}
    for letra in texto.lower():
        if letra.isalpha():
            conteo[letra] = conteo.get(letra, 0) + 1
    return conteo
