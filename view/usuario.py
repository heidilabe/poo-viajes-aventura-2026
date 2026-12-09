from model.usuario import Usuario
from repositorio.usuario_repositorio import UsuarioRepositorio
from .validaciones import validar_nombre, validar_correo, validar_clave

def registrar_usuario(repo: UsuarioRepositorio):
    """ Registra usuario en la base de datos """
    print("\n Ingrese datos del usuario")

    nombre = str(input(" - Nombre : "))
    while not validar_nombre(nombre):
        print(" Nombre no válido (no puede estar vacío ni contener @).")
        nombre = str(input(" - Nombre : "))

    correo = str(input(" - Correo : "))
    while not validar_correo(correo):
        print(" Correo no válido (ejemplo: nombre@mail.com).")
        correo = str(input(" - Correo : "))

    clave = str(input(" - Clave (mínimo 8 caracteres) : "))
    while not validar_clave(clave):
        print(" Clave no válida (debe tener entre 8 y 72 caracteres).")
        clave = str(input(" - Clave (mínimo 8 caracteres) : "))

    usuario = Usuario(nombre, correo, clave)

    if repo.guardar(usuario, clave):
        print("\n Usuario creado")
    else:
        print("\n No se pudo crear el usuario")

def inicio_sesion(repo: UsuarioRepositorio):
    """ Valida inicio de sesión contra la base de datos """
    correo = str(input("  Ingrese su correo     : "))
    clave = str(input("  Ingrese su contraseña : "))

    usuario = repo.iniciar_sesion(correo, clave)

    if usuario:
        print(f"\n Inicio de sesión correcto, bienvenid@ {usuario.obtener_nombre()}.")
        return usuario
    else:
        print("\n Credenciales incorrectas, intente nuevamente.")
        return False