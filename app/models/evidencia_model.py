from app.conexion import mysql, get_cursor

class Evidencia:

    @staticmethod
    def guardar(solicitud_id, archivo):
        cursor = get_cursor()

        imagen = archivo.read()
        tipo_mime = archivo.mimetype

        query = """
            INSERT INTO evidencias (solicitud_id, imagen, tipo_mime)
            VALUES (%s, %s, %s)
        """

        cursor.execute(query, (solicitud_id, imagen, tipo_mime))
        mysql.connection.commit()
        cursor.close()

    @staticmethod
    def obtener_por_solicitud(solicitud_id):
        cursor = get_cursor() 

        query = "SELECT id FROM evidencias WHERE solicitud_id = %s"
        cursor.execute(query, (solicitud_id,))

        data = cursor.fetchall()
        cursor.close()

        return data