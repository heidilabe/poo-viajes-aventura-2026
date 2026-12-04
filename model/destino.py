class Destino():
    def __init__(self, nombre: str, descripcion: str, costo: float):
        self.__nombre = nombre
        self.__descripcion = descripcion
        self.__costo = costo

    def obtener_nombre(self):
        return self.__nombre

    def obtener_descripcion(self):
        return self.__descripcion

    def obtener_costo(self):
        return self.__costo

    def mostrar_datos(self):
        return f"Destino\n Nombre: {self.__nombre} | Descripcion: {self.__descripcion} | Costo: {self.__costo}"