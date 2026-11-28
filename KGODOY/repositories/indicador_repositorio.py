import oracledb
from models.conexion import ConexionBD


class IndicadorRepositorio:
    def guardar(self, indicador, usuario_consulta):
        bd = ConexionBD()
        conexion = bd.conexion
        cursor = bd.cursor

        try:
            if conexion is None or cursor is None:
                return False

            cursor.execute(
                """
                INSERT INTO historial_indicadores (
                    codigo_indicador,
                    nombre_indicador,
                    unidad_medida,
                    valor,
                    fecha_indicador,
                    usuario_consulta
                )
                VALUES (
                    :codigo,
                    :nombre,
                    :unidad,
                    :valor,
                    :fecha,
                    :usuario
                )
                """,
                {
                    "codigo": indicador["codigo_indicador"],
                    "nombre": indicador["nombre_indicador"],
                    "unidad": indicador["unidad_medida"],
                    "valor": indicador["valor"],
                    "fecha": indicador["fecha_indicador"],
                    "usuario": usuario_consulta
                }
            )

            conexion.commit()
            return True

        except oracledb.DatabaseError:
            if conexion is not None:
                conexion.rollback()
            return False

        finally:
            if cursor is not None:
                cursor.close()

            if conexion is not None:
                conexion.close()