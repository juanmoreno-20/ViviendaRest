from app.conexion import mysql, get_cursor
from werkzeug.security import generate_password_hash, check_password_hash


class Empleado:

    # =========================
    # CREAR EMPLEADO
    # =========================
    @staticmethod
    def crear(
        nombre,
        apellido,
        correo,
        password,
        rol,
        celular
    ):

        cursor = mysql.connection.cursor()

        password_hash = generate_password_hash(password)

        query = """
            INSERT INTO empleados
            (
                nombre,
                apellido,
                correo,
                password,
                rol,
                celular
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        cursor.execute(query, (
            nombre,
            apellido,
            correo,
            password_hash,
            rol,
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
            FROM empleados
            WHERE correo = %s
        """

        cursor.execute(query, (correo,))

        data = cursor.fetchone()

        cursor.close()

        return data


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
            FROM empleados
            WHERE id = %s
        """

        cursor.execute(query, (user_id,))

        data = cursor.fetchone()

        cursor.close()

        return data


    # =========================
    # OBTENER TÉCNICOS
    # =========================
    @staticmethod
    def obtener_tecnicos():

        cursor = get_cursor()

        query = """
            SELECT *
            FROM empleados
            WHERE rol = 'tecnico'
            ORDER BY id DESC
        """

        cursor.execute(query)

        data = cursor.fetchall()

        cursor.close()

        return data


    # =========================
    # OBTENER ADMINS
    # =========================
    @staticmethod
    def obtener_admins():

        cursor = get_cursor()

        query = """
            SELECT *
            FROM empleados
            WHERE rol = 'admin'
            ORDER BY id DESC
        """

        cursor.execute(query)

        data = cursor.fetchall()

        cursor.close()

        return data


    # =========================
    # OBTENER TODOS
    # =========================
    @staticmethod
    def obtener_todos():

        cursor = get_cursor()

        query = """
            SELECT *
            FROM empleados
            ORDER BY id DESC
        """

        cursor.execute(query)

        data = cursor.fetchall()

        cursor.close()

        return data