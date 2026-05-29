from app.conexion import mysql, get_cursor

class Historial:

    @staticmethod
    def agregar(solicitud_id, estado, comentario=""):
        cursor = mysql.connection.cursor()

        query = """
            INSERT INTO historial (solicitud_id, estado, comentario)
            VALUES (%s, %s, %s)
        """

        cursor.execute(query, (solicitud_id, estado, comentario))
        mysql.connection.commit()
        cursor.close()

    @staticmethod
    def obtener(solicitud_id):
        cursor = mysql.connection.cursor()
        query = """
            SELECT estado, comentario, fecha 
            FROM historial 
            WHERE solicitud_id = %s
            ORDER BY fecha ASC
        """
        cursor.execute(query, (solicitud_id,))
        data = cursor.fetchall()
        cursor.close()
        return data
    
    @staticmethod
    def obtener_por_usuario(usuario_id):
        cursor = get_cursor()

        query = """
            SELECT h.*, s.titulo
            FROM historial h
            JOIN solicitudes s ON h.solicitud_id = s.id
            WHERE s.tecnico_id = %s
            ORDER BY h.id DESC
        """

        cursor.execute(query, (usuario_id,))
        data = cursor.fetchall()

        cursor.close()
        return data