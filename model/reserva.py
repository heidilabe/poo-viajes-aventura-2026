from .usuario import Usuario
from .paquete_turistico import PaqueteTuristico

class Reserva():
    def __init__(self, fecha: str, estado: str, usuario: Usuario, paquete: PaqueteTuristico):
        self.__fecha = fecha
        self.__estado = estado or "Confirmada"
        self.__usuario = usuario
        self.__paquete = paquete

    def obtener_fecha(self):
        return self.__fecha

    def obtener_estado(self):
        return self.__estado

    def obtener_usuario(self):
        return self.__usuario

    def obtener_paquete(self):
        return self.__paquete

    def mostrar_resumen(self):
        return f"Reserva\n Fecha: {self.__fecha} | Usuario: {self.__usuario.obtener_nombre()} | Paquete: {self.__paquete.obtener_nombre()} | Costo: {self.__paquete.calcular_costo()} | Estado: {self.__estado}"