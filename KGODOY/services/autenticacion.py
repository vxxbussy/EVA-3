import bcrypt
import oracledb
from models.conexion import ConexionBD


class Autenticacion:
    def registrar_usuario(self, username, password):
        username = (username or "").strip().lower()

        if not username or not password:
            return False

        password_bytes = password.encode("utf-8")

        if len(password_bytes) > 72:
            return False

        password_hash = bcrypt.hashpw(
            password_bytes,
            bcrypt.gensalt()
        ).decode("ascii")

        bd = ConexionBD()
        conexion = bd.conexion
        cursor = bd.cursor

        try:
            if conexion is None or cursor is None:
                return False

            cursor.execute(
                """
                INSERT INTO usuarios_app (username, password_hash)
                VALUES (:username, :password_hash)
                """,
                {
                    "username": username,
                    "password_hash": password_hash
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

    def iniciar_sesion(self, username, password):
        username = (username or "").strip().lower()

        if not username or not password:
            return False

        password_bytes = password.encode("utf-8")

        if len(password_bytes) > 72:
            return False

        bd = ConexionBD()
        conexion = bd.conexion
        cursor = bd.cursor

        try:
            if conexion is None or cursor is None:
                return False

            cursor.execute(
                """
                SELECT password_hash
                FROM usuarios_app
                WHERE username = :username
                """,
                {"username": username}
            )

            fila = cursor.fetchone()

            if fila is None:
                return False

            hash_guardado = fila[0]

            if isinstance(hash_guardado, str):
                hash_guardado = hash_guardado.encode("ascii")

            return bcrypt.checkpw(password_bytes, hash_guardado)

        except oracledb.DatabaseError:
            if conexion is not None:
                conexion.rollback()
            return False

        except (ValueError, TypeError):
            return False

        finally:
            if cursor is not None:
                cursor.close()

            if conexion is not None:
                conexion.close()