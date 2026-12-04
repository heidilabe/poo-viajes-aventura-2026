class PaqueteTuristico():
    def __init__(self, nombre: str, fecha_inicio: str, fecha_fin: str, cupos: int, destinos: list):
        self.__nombre = nombre
        self.__fecha_inicio = fecha_inicio
        self.__fecha_fin = fecha_fin
        self.__cupos = cupos
        self.__destinos = destinos

    def obtener_nombre(self):
        return self.__nombre

    def obtener_fecha_inicio(self):
        return self.__fecha_inicio

    def obtener_fecha_fin(self):
        return self.__fecha_fin

    def obtener_cupos(self):
        return self.__cupos

    def obtener_destinos(self):
        return self.__destinos

    def calcular_costo(self):
        total = 0
        for destino in self.__destinos:
            total = total + destino.obtener_costo()
        return total

    def consultar_disponibilidad(self):
        if self.__cupos > 0:
            return True
        else:
            return False