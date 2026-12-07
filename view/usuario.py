from model.usuario import Usuario

def registrar_usuario():
    """ Registra usuario """
    print("\n Ingrese datos del usuario")
    nombre = str(input(" - Nombre : "))
    correo = str(input(" - Correo : "))
    clave = str(input(" - Clave  : "))

    usuario = Usuario(nombre, correo, clave)

    print("\n Usuario creado")
    return usuario

def inicio_sesion(usuario: Usuario):
    """ Valida inicio de sesión con usuario en memoria """
    correo = str(input("  Ingrese su correo     : "))
    clave = str(input("  Ingrese su contraseña : "))

    if usuario.autenticar(correo, clave):
        print(f"\n Inicio de sesión correcto, bienvenid@ {usuario.obtener_nombre()}.")
        return True
    else:
        print("\n Credenciales incorrectas, intente nuevamente.")
        return False