import os
import oracledb


class ConexionBD:
    def __init__(self):
        self.conexion = None
        self.cursor = None

        usuario = os.environ.get("ORACLE_USER")
        password = os.environ.get("ORACLE_PASSWORD")
        dsn = os.environ.get("ORACLE_DSN")

        if not usuario or not password or not dsn:
            print("Faltan las variables de conexión a Oracle.")
            return

        try:
            self.conexion = oracledb.connect(
                user=usuario,
                password=password,
                dsn=dsn
            )
            self.cursor = self.conexion.cursor()

        except oracledb.Error:
            self.conexion = None
            self.cursor = None
            print("No se pudo conectar a Oracle. Revisa la conexión.")