def generar_aleatorios(n, minimo, maximo):
    import random
    return [random.randint(minimo, maximo) for _ in range(n)]