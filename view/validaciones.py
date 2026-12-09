def validar_texto(texto: str) -> bool:
    """ Debe ser texto y no estar vacío """
    if isinstance(texto, str) and texto.strip() != "":
        return True
    else:
        return False

def validar_nombre(nombre: str) -> bool:
    """ Debe ser texto, no tener @ y caber en la base de datos (máximo 100 caracteres) """
    if validar_texto(nombre) and "@" not in nombre and len(nombre) <= 100:
        return True
    else:
        return False

def validar_correo(correo: str) -> bool:
    """ Debe tener un solo @, texto antes, un punto en el dominio, sin espacios y máximo 100 caracteres """
    if not isinstance(correo, str) or " " in correo or correo.count("@") != 1 or len(correo) > 100:
        return False

    partes = correo.split("@")
    usuario = partes[0]
    dominio = partes[1]

    if usuario != "" and "." in dominio and not dominio.startswith(".") and not dominio.endswith("."):
        return True
    else:
        return False

def validar_clave(clave: str) -> bool:
    """ Debe tener entre 8 y 72 caracteres y no ser solo espacios """
    if isinstance(clave, str) and clave.strip() != "" and 8 <= len(clave.encode('utf-8')) <= 72:
        return True
    else:
        return False