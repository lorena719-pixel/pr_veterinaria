def correo_valido(texto):
    if texto.count("@") != 1:
        return False
    usuario, dominio = texto.split("@")
    return (
        bool(usuario) and "." in dominio
        and not dominio.startswith(".")
        and not dominio.endswith(".")
    )

def celular_valido(texto):
    return len(texto) == 10 and texto.isdigit() and texto.startswith("3")