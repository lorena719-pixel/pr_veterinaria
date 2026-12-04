def calcular_iva(valor, tarifa=0.19):
    "Calcula el IVA de un valor dado y una tarifa especificada"
    if valor < 0:
        raise ValueError("lo siento, el valor no puede ser negativo.")
    return round(valor * tarifa, 2)