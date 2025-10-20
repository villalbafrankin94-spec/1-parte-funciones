def reemplazar_vocales(texto):
    reemplazo = {"a": "1", "e": "2", "i": "3", "o": "4", "u": "5"}
    return "".join(reemplazo.get(c.lower(), c) for c in texto)
