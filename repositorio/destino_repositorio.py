import psycopg

from config.app_config import conectar_db
from model.destino import Destino

class DestinoRepositorio():
    def __init__(self):
        self.crear_tabla()

    def crear_tabla(self):
        """ Crea la tabla destinos si no existe """
        consulta_sql = """
            create table if not exists destinos (
                id bigint generated always as identity primary key,
                nombre varchar(100) not null unique,
                descripcion varchar(255),
                costo numeric(12, 2) not null
            )
        """
        conn = None
        cursor = None

        try:
            conn = conectar_db()

            if conn:
                cursor = conn.cursor()
                cursor.execute(consulta_sql)
                conn.commit()

                print("[INFO] Tabla destinos lista")
        except Exception as e:
            if conn:
                conn.rollback()

            print(f"[ERROR] Creación de tabla destinos | {e}")
        finally:
            if cursor:
                cursor.close()

            if conn:
                conn.close()

    def guardar(self, destino: Destino):
        """ Registra un destino nuevo """
        consulta_insert = "insert into destinos (nombre, descripcion, costo) values (%s, %s, %s)"
        conn = None
        cursor = None

        try:
            conn = conectar_db()

            if conn:
                cursor = conn.cursor()
                cursor.execute(consulta_insert, (destino.obtener_nombre(), destino.obtener_descripcion(), destino.obtener_costo()))
                conn.commit()

                print("[INFO] Destino guardado correctamente")
                return True
        except psycopg.errors.UniqueViolation:
            if conn:
                conn.rollback()

            print("[WARNING] El destino ya existe")
        except Exception as e:
            if conn:
                conn.rollback()

            print(f"[ERROR] Destino no guardado | {e}")
        finally:
            if cursor:
                cursor.close()

            if conn:
                conn.close()

        return False

    def listar(self):
        """ Devuelve la lista de destinos guardados """
        consulta_select = "select nombre, descripcion, costo from destinos order by nombre"
        destinos = []
        conn = None
        cursor = None

        try:
            conn = conectar_db()

            if conn:
                cursor = conn.cursor()
                cursor.execute(consulta_select)

                for fila in cursor.fetchall():
                    destinos.append(Destino(fila[0], fila[1], float(fila[2])))
        except Exception as e:
            print(f"[ERROR] No se pudo listar los destinos | {e}")
        finally:
            if cursor:
                cursor.close()

            if conn:
                conn.close()

        return destinos

    def actualizar(self, nombre_actual: str, destino: Destino):
        """ Modifica los datos de un destino """
        consulta_update = """
            update destinos set nombre = %s, descripcion = %s, costo = %s
            where nombre = %s
        """
        conn = None
        cursor = None

        try:
            conn = conectar_db()

            if conn:
                cursor = conn.cursor()
                cursor.execute(consulta_update, (destino.obtener_nombre(), destino.obtener_descripcion(), destino.obtener_costo(), nombre_actual))
                conn.commit()

                if cursor.rowcount > 0:
                    print("[INFO] Destino actualizado correctamente")
                    return True
                else:
                    print("[WARNING] No existe un destino con ese nombre")
        except psycopg.errors.UniqueViolation:
            if conn:
                conn.rollback()

            print("[WARNING] Ya existe otro destino con ese nombre")
        except Exception as e:
            if conn:
                conn.rollback()

            print(f"[ERROR] No se pudo actualizar el destino | {e}")
        finally:
            if cursor:
                cursor.close()

            if conn:
                conn.close()

        return False

    def eliminar(self, nombre: str):
        """ Elimina un destino """
        consulta_delete = "delete from destinos where nombre = %s"
        conn = None
        cursor = None

        try:
            conn = conectar_db()

            if conn:
                cursor = conn.cursor()
                cursor.execute(consulta_delete, (nombre,))
                conn.commit()

                if cursor.rowcount > 0:
                    print("[INFO] Destino eliminado correctamente")
                    return True
                else:
                    print("[WARNING] No existe un destino con ese nombre")
        except Exception as e:
            if conn:
                conn.rollback()

            print(f"[ERROR] No se pudo eliminar el destino | {e}")
        finally:
            if cursor:
                cursor.close()

            if conn:
                conn.close()

        return False