from app.models.usuario_model import Usuario
from app.models.empleado_model import Empleado

class AuthService:

    # =========================
    # REGISTRAR CIUDADANO
    # =========================
    @staticmethod
    def registrar(data):

        Usuario.crear(
            data['nombre'],
            data['apellido'],
            data['correo'],
            data['password'],
            data['celular']
        )

    # =========================
    # LOGIN GLOBAL
    # =========================
    @staticmethod
    def login(correo, password):

        # =====================================
        # BUSCAR EN EMPLEADOS
        # =====================================
        empleado = Empleado.obtener_por_correo(correo)

        if empleado:

            if Empleado.verificar_password(password, empleado['password']):
                return {
                    'id': empleado['id'],
                    'nombre': empleado['nombre'],
                    'apellido': empleado['apellido'],
                    'correo': empleado['correo'],
                    'rol': empleado['rol']
                }

        # =====================================
        # BUSCAR EN USUARIOS
        # =====================================
        usuario = Usuario.obtener_por_correo(correo)

        if usuario:

            if Usuario.verificar_password(password, usuario['password']):
                return {
                    'id': usuario['id'],
                    'nombre': usuario['nombre'],
                    'apellido': usuario['apellido'],
                    'correo': usuario['correo'],
                    'rol': 'ciudadano'
                }

        return None