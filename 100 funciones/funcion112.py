import string
def contar_signos(texto):
    return sum(1 for c in texto if c in string.punctuation)