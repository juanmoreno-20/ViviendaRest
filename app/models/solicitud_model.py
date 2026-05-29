from app.conexion import mysql, get_cursor

class Solicitud:

    # =========================
    # CREAR SOLICITUD
    # =========================
    @staticmethod
    def crear(usuario_id, titulo, descripcion, direccion, barrio):

        cursor = mysql.connection.cursor()

        query = """
            INSERT INTO solicitudes
            (
                usuario_id,
                titulo,
                descripcion,
                direccion,
                barrio,
                estado
            )
            VALUES (%s, %s, %s, %s, %s, 'pendiente')
        """

        cursor.execute(query, (
            usuario_id,
            titulo,
            descripcion,
            direccion,
            barrio
        ))

        mysql.connection.commit()

        solicitud_id = cursor.lastrowid

        cursor.close()

        return solicitud_id


    # =========================
    # OBTENER TODAS
    # =========================
    @staticmethod
    def obtener_todas():

        cursor = get_cursor()

        query = """
            SELECT 
                s.*,

                e.nombre AS tecnico_nombre,
                e.apellido AS tecnico_apellido

            FROM solicitudes s

            LEFT JOIN empleados e
                ON s.tecnico_id = e.id
            """

        cursor.execute(query)

        data = cursor.fetchall()

        cursor.close()

        return data


    # =========================
    # OBTENER POR USUARIO
    # =========================
    @staticmethod
    def obtener_por_usuario(usuario_id):

        cursor = get_cursor()

        query = """
            SELECT *
            FROM solicitudes
            WHERE usuario_id = %s
        """

        cursor.execute(query, (usuario_id,))

        data = cursor.fetchall()

        cursor.close()

        return data


    # =========================
    # OBTENER POR TÉCNICO
    # =========================
    @staticmethod
    def obtener_por_tecnico(tecnico_id):

        cursor = get_cursor()

        query = """
            SELECT 
                s.*,
                u.nombre,
                u.apellido

            FROM solicitudes s

            LEFT JOIN usuarios u
                ON s.usuario_id = u.id

            WHERE s.tecnico_id = %s
            """

        cursor.execute(query, (tecnico_id,))

        data = cursor.fetchall()

        cursor.close()

        return data


    # =========================
    # CAMBIAR ESTADO
    # =========================
    @staticmethod
    def cambiar_estado(solicitud_id, estado):

        cursor = mysql.connection.cursor()

        query = """
            UPDATE solicitudes
            SET estado = %s
            WHERE id = %s
        """

        cursor.execute(query, (estado, solicitud_id))

        mysql.connection.commit()

        cursor.close()


    # =========================
    # ASIGNAR TÉCNICO
    # =========================
    @staticmethod
    def asignar_tecnico(solicitud_id, tecnico_id):

        cursor = mysql.connection.cursor()

        query = """
            UPDATE solicitudes
            SET tecnico_id = %s,
                estado = 'revision'
            WHERE id = %s
        """

        cursor.execute(query, (
            tecnico_id,
            solicitud_id
        ))

        mysql.connection.commit()

        cursor.close()