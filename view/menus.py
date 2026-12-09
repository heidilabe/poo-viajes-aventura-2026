from .usuario import registrar_usuario, inicio_sesion

def menu_principal(repo, validador, usuario, sesion):
    print("=====" * 6)
    print("\n Seleccione una opción:")

    opcion = str(input(
        "\n 1 : Iniciar sesión" +
        "\n 2 : Terminar programa" +
        "\n 3 : Registrar usuario" +
        "\n\n Opción : "
    ))

    if opcion not in ("1", "2", "3"):
        print(" Opción no válida, intente nuevamente.")
    else:
        if opcion == "1":
            usuario = inicio_sesion(repo)

            if usuario:
                sesion = True

        if opcion == "2":
            print(" Que le vaya bien.")
            validador = False
            sesion = False

        if opcion == "3":
            registrar_usuario(repo)

    return validador, usuario, sesion