class Usuario():
    def __init__(self, nombre: str, correo: str, clave: str):
        self.__nombre = nombre
        self.__correo = correo
        self.__clave = clave

    def obtener_nombre(self):
        return self.__nombre

    def obtener_correo(self):
        return self.__correo

    def autenticar(self, correo: str, clave: str):
        if self.__correo == correo and self.__clave == clave:
            return True
        else:
            return False

    def mostrar_datos(self):
        return f"Usuario\n Nombre: {self.__nombre} | Correo: {self.__correo}"