from app.conexion import mysql, get_cursor
from werkzeug.security import generate_password_hash, check_password_hash

class Usuario:

    # =========================
    # CREAR CIUDADANO
    # =========================
    @staticmethod
    def crear(
        nombre,
        apellido,
        correo,
        password,
        celular
    ):

        cursor = mysql.connection.cursor()

        password_hash = generate_password_hash(password)

        query = """
            INSERT INTO usuarios
            (
                nombre,
                apellido,
                correo,
                password,
                rol,
                celular
            )
            VALUES (%s, %s, %s, %s, 'ciudadano', %s)
        """

        cursor.execute(query, (
            nombre,
            apellido,
            correo,
            password_hash,
            celular
        ))

        mysql.connection.commit()

        cursor.close()

    # =========================
    # OBTENER POR CORREO
    # =========================
    @staticmethod
    def obtener_por_correo(correo):

        cursor = get_cursor()

        query = """
            SELECT *
            FROM usuarios
            WHERE correo = %s
        """

        cursor.execute(query, (correo,))

        user = cursor.fetchone()

        cursor.close()

        return user

    # =========================
    # VERIFICAR PASSWORD
    # =========================
    @staticmethod
    def verificar_password(
        password_ingresada,
        password_hash
    ):

        return check_password_hash(
            password_hash,
            password_ingresada
        )

    # =========================
    # OBTENER POR ID
    # =========================
    @staticmethod
    def obtener_por_id(user_id):

        cursor = get_cursor()

        query = """
            SELECT *
            FROM usuarios
            WHERE id = %s
        """

        cursor.execute(query, (user_id,))

        user = cursor.fetchone()

        cursor.close()

        return user

    # =========================
    # OBTENER TODOS LOS CIUDADANOS
    # =========================
    @staticmethod
    def obtener_todos():

        cursor = get_cursor()

        query = """
            SELECT *
            FROM usuarios
            ORDER BY id DESC
        """

        cursor.execute(query)

        data = cursor.fetchall()

        cursor.close()

        return data