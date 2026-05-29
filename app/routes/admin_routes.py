from flask import Blueprint, render_template, request, redirect, session
from app.conexion import get_cursor
from app.models.solicitud_model import Solicitud
from app.models.usuario_model import Usuario
from app.models.empleado_model import Empleado
from app.models.historial_model import Historial

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# =========================
# DASHBOARD
# =========================
@admin_bp.route('/dashboard')
def dashboard():

    if 'rol' not in session:
        return redirect('/auth/login')

    if session['rol'] != 'admin':
        return redirect('/auth/login')

    cursor = get_cursor()

    tecnico_id = request.args.get(
        'tecnico_id',
        ''
    )

    estado = request.args.get(
        'estado',
        ''
    )

    fecha_inicio = request.args.get(
        'fecha_inicio',
        ''
    )

    fecha_fin = request.args.get(
        'fecha_fin',
        ''
    )

    query = """
        SELECT *
        FROM solicitudes
        WHERE 1=1
    """

    params = []

    # =========================
    # FILTRO TÉCNICO
    # =========================
    if tecnico_id:

        query += """
            AND tecnico_id = %s
        """

        params.append(tecnico_id)

    # =========================
    # FILTRO ESTADO
    # =========================
    if estado:

        query += """
            AND estado = %s
        """

        params.append(estado)

    # =========================
    # FILTRO FECHAS
    # =========================
    if fecha_inicio and fecha_fin:

        query += """
            AND DATE(fecha_creacion)
            BETWEEN %s AND %s
        """

        params.extend([
            fecha_inicio,
            fecha_fin
        ])

    cursor.execute(
        query,
        tuple(params)
    )

    solicitudes = cursor.fetchall()

    # =========================
    # KPIs
    # =========================
    estados = {
        'pendiente': 0,
        'revision': 0,
        'en_reparacion': 0,
        'finalizado': 0
    }

    for s in solicitudes:

        if s['estado'] in estados:
            estados[s['estado']] += 1

    total = len(solicitudes)

    # =========================
    # HISTÓRICO
    # =========================
    cursor.execute(
        """
        SELECT
            DATE(fecha_creacion) as fecha,
            COUNT(*) as total

        FROM solicitudes

        GROUP BY DATE(fecha_creacion)

        ORDER BY fecha ASC
        """
    )

    fechas = cursor.fetchall()

    fechas_labels = [
        str(f['fecha'])
        for f in fechas
    ]

    fechas_valores = [
        f['total']
        for f in fechas
    ]

    # TECNICOS
    tecnicos = Empleado.obtener_tecnicos()

    cursor.close()

    return render_template(
        'admin/dashboard.html',

        estados=estados,
        total=total,

        tecnicos=tecnicos,

        fechas_labels=fechas_labels,
        fechas_valores=fechas_valores,

        tecnico_id=tecnico_id,
        estado=estado,
        fecha_inicio=fecha_inicio,
        fecha_fin=fecha_fin
    )

# =========================
# SOLICITUDES
# =========================
@admin_bp.route('/solicitudes')
def solicitudes():

    if 'rol' not in session:
        return redirect('/auth/login')

    if session['rol'] != 'admin':
        return redirect('/auth/login')

    solicitudes = Solicitud.obtener_todas()

    tecnicos = Empleado.obtener_tecnicos()

    return render_template(
        'admin/solicitudes.html',
        solicitudes=solicitudes,
        tecnicos=tecnicos
    )

# =========================
# ASIGNAR TÉCNICO
# =========================
@admin_bp.route('/asignar', methods=['POST'])
def asignar_tecnico():

    if 'rol' not in session:
        return redirect('/auth/login')

    if session['rol'] != 'admin':
        return redirect('/auth/login')

    solicitud_id = request.form[
        'solicitud_id'
    ]

    tecnico_id = request.form[
        'tecnico_id'
    ]

    # ASIGNAR
    Solicitud.asignar_tecnico(
        solicitud_id,
        tecnico_id
    )

    # HISTORIAL
    Historial.agregar(
        solicitud_id,
        'revision',
        'Asignado a técnico'
    )

    return redirect(
        '/admin/solicitudes'
    )

# =========================
# CAMBIAR ESTADO
# =========================
@admin_bp.route('/estado', methods=['POST'])
def cambiar_estado():

    if 'rol' not in session:
        return redirect('/auth/login')

    if session['rol'] != 'admin':
        return redirect('/auth/login')

    solicitud_id = request.form[
        'solicitud_id'
    ]

    estado = request.form[
        'estado'
    ]

    # ACTUALIZAR
    Solicitud.cambiar_estado(
        solicitud_id,
        estado
    )

    # HISTORIAL
    Historial.agregar(
        solicitud_id,
        estado,
        f'Estado cambiado a {estado}'
    )

    return redirect(
        '/admin/solicitudes'
    )

# =========================
# VER USUARIOS
# =========================
@admin_bp.route('/usuarios')
def ver_usuarios():

    if 'rol' not in session:
        return redirect('/auth/login')

    if session['rol'] != 'admin':
        return redirect('/auth/login')

    usuarios = Usuario.obtener_todos()

    return render_template(
        'admin/usuarios.html',
        usuarios=usuarios
    )


# =========================
# VER EMPLEADOS
# =========================
@admin_bp.route('/empleados')
def empleados():

    if 'rol' not in session:
        return redirect('/auth/login')

    if session['rol'] != 'admin':
        return redirect('/auth/login')

    empleados = Empleado.obtener_todos()

    return render_template(
        'admin/empleados.html',
        empleados=empleados
    )

# =========================
# GESTIÓN TÉCNICOS
# =========================
@admin_bp.route('/tecnicos', methods=['GET', 'POST'])
def tecnicos():

    if 'rol' not in session:
        return redirect('/auth/login')

    if session['rol'] != 'admin':
        return redirect('/auth/login')

    # =========================
    # CREAR TÉCNICO
    # =========================
    if request.method == 'POST':

        nombre = request.form['nombre']
        apellido = request.form['apellido']
        correo = request.form['correo']
        celular = request.form['celular']
        password = request.form['password']

        Empleado.crear(
            nombre,
            apellido,
            correo,
            password,
            'tecnico',
            celular
        )

        return redirect(
            '/admin/tecnicos'
        )

    # =========================
    # LISTAR TÉCNICOS
    # =========================
    tecnicos = Empleado.obtener_tecnicos()

    return render_template(
        'admin/tecnicos.html',
        tecnicos=tecnicos
    )