from view.menus import menu_principal

def main():
    validador = True
    usuario = None
    sesion = None

    while validador and not sesion:
        validador, usuario, sesion = menu_principal(validador, usuario, sesion)

    while sesion:
        print(f"\n Sesión iniciada con usuario {usuario.obtener_nombre()}")

        opcion = str(input("\n ¿Desea cerrar sesión? (Si | No) "))

        if opcion == "Si":
            print("\n Que tenga un buen día.")
            sesion = None

if __name__ == "__main__":
    main()