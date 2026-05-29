from app.models.solicitud_model import Solicitud
from app.models.historial_model import Historial

class SolicitudService:

    @staticmethod
    def crear(data, user_id):
        solicitud_id = Solicitud.crear(
            user_id,
            data['titulo'],
            data['descripcion'],
            data['direccion'],
        )

        # Registrar en historial
        Historial.agregar(solicitud_id, 'pendiente', 'Solicitud creada')

        return solicitud_id