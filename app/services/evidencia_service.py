from app.models.evidencia_model import Evidencia

class EvidenciaService:

    @staticmethod
    def guardar_multiples(solicitud_id, archivos):
        for archivo in archivos:
            if archivo.filename != "":
                Evidencia.guardar(solicitud_id, archivo)