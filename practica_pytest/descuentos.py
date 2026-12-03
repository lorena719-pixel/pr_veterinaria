def aplicar_desc(precio, porcentaje):
    "devuelve el precio con el descuento aplicado"
    if precio < 0:
        raise ValueError("Lo siento, el precio no puede ser negativo.")
    if not 0 <= porcentaje <=100:
        raise ValueError("Recuerda: el porcentaje de descuento debe estar entre 0 y 100.")
    return round(precio * (1 - porcentaje / 100), 2)