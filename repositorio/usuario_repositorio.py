""" Ete archivo registra usuarios y permite iniciar sesion
Utiliza bcrypt para proteger las contraseñas antes de guardarlas en la base de datos y verificar que sean correctas al ingressar."""

import bcrypt
import psycopg

from config.app_config import conectar_db
from model.usuario import Usuario

class UsuarioRepositorio():
    def __init__(self):
        self.crear_tabla()

    def crear_tabla(self):
        """ Crea la tabla usuarios si no existe """
        consulta_sql = """
            create table if not exists usuarios (
                id bigint generated always as identity primary key,
                nombre varchar(100) not null,
                correo varchar(100) not null unique,
                clave varchar(100) not null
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

                print("[INFO] Tabla usuarios lista")
        except Exception as e:
            if conn:
                conn.rollback()

            print(f"[ERROR] Creación de tabla usuarios | {e}")
        finally:
            if cursor:
                cursor.close()

            if conn:
                conn.close()

    def guardar(self, usuario: Usuario, clave: str):
        """ Registra un usuario con su clave cifrada """
        consulta_insert = "insert into usuarios (nombre, correo, clave) values (%s, %s, %s)"
        conn = None
        cursor = None

        try:
            clave_bytes = clave.encode('utf-8')                 
            salt = bcrypt.gensalt()                             
            clave_encriptada = bcrypt.hashpw(clave_bytes, salt) 
            clave_str = clave_encriptada.decode('utf-8')        

            conn = conectar_db()

            if conn:
                cursor = conn.cursor()
                cursor.execute(consulta_insert, (usuario.obtener_nombre(), usuario.obtener_correo(), clave_str))
                conn.commit()

                print("[INFO] Usuario registrado correctamente")
                return True
        except psycopg.errors.UniqueViolation:
            if conn:
                conn.rollback()

            print("[WARNING] El correo ya está registrado")
        except Exception as e:
            if conn:
                conn.rollback()

            print(f"[ERROR] Usuario no registrado | {e}")
        finally:
            if cursor:
                cursor.close()

            if conn:
                conn.close()

        return False

    def iniciar_sesion(self, correo: str, clave: str):
        """ Valida el correo y la clave contra la base de datos. Si son correctos devuelve el usuario, si no devuelve False """
        consulta_select = "select nombre, clave from usuarios where correo = %s"
        conn = None
        cursor = None

        try:
            conn = conectar_db()

            if conn:
                cursor = conn.cursor()
                cursor.execute(consulta_select, (correo,))
                fila = cursor.fetchone()

                if fila:
                    
                    clave_bd_bytes = fila[1].encode('utf-8')
                    clave_bytes = clave.encode('utf-8')

                    if bcrypt.checkpw(clave_bytes, clave_bd_bytes):
                        print("[INFO] Ingreso correcto")
                        return Usuario(fila[0], correo, clave)

                print("[ERROR] Credenciales incorrectas")
            else:
                print("[ERROR] No se pudo conectar a la base de datos")
        except Exception as e:
            print(f"[ERROR] Inicio de sesión | {e}")
        finally:
            if cursor:
                cursor.close()

            if conn:
                conn.close()

        return False