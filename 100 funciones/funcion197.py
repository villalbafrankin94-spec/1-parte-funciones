def es_contrasena_segura(contra):
    return (
        len(contra) >= 8 and
        any(c.isupper() for c in contra) and
        any(c.islower() for c in contra) and
        any(c.isdigit() for c in contra)
    )