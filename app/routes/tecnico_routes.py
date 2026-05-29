from flask import Blueprint, render_template, request, redirect, session
from app.conexion import get_cursor
from app.models.solicitud_model import Solicitud
from app.models.historial_model import Historial
from app.models.evidencia_model import Evidencia
from app.models.empleado_model import Empleado
from app.services.evidencia_service import EvidenciaService
from datetime import datetime

tecnico_bp = Blueprint('tecnico', __name__, url_prefix='/tecnico')

# =========================
# SOLICITUDES
# =========================
@tecnico_bp.route('/solicitudes')
def dashboard():

    if 'user_id' not in session:
        return redirect('/auth/login')

    if session['rol'] != 'tecnico':
        return redirect('/auth/login')

    solicitudes = Solicitud.obtener_por_tecnico(
        session['user_id']
    )

    for s in solicitudes:
        s['imagenes'] = Evidencia.obtener_por_solicitud(
            s['id']
        )

    return render_template(
        'tecnico/solicitudes.html',
        solicitudes=solicitudes
    )

# =========================
# DETALLE SOLICITUD
# =========================
@tecnico_bp.route('/detalle/<int:id>', methods=['GET', 'POST'])
def detalle(id):

    if 'user_id' not in session:
        return redirect('/auth/login')

    if session['rol'] != 'tecnico':
        return redirect('/auth/login')

    # =========================
    # SUBIR EVIDENCIAS
    # =========================
    if request.method == 'POST':

        archivos = request.files.getlist(
            'evidencias'
        )

        EvidenciaService.guardar_multiples(
            id,
            archivos
        )

        Historial.agregar(
            id,
            'en_reparacion',
            'Evidencias agregadas por técnico'
        )

        return redirect(
            f'/tecnico/detalle/{id}'
        )

    imagenes = Evidencia.obtener_por_solicitud(id)

    return render_template(
        'tecnico/detalle.html',
        solicitud_id=id,
        imagenes=imagenes
    )

# =========================
# CAMBIAR ESTADO
# =========================
@tecnico_bp.route('/estado', methods=['POST'])
def cambiar_estado():

    if 'user_id' not in session:
        return redirect('/auth/login')

    solicitud_id = request.form['solicitud_id']
    estado = request.form['estado']

    # ACTUALIZAR
    Solicitud.cambiar_estado(
        solicitud_id,
        estado
    )

    # HISTORIAL
    Historial.agregar(
        solicitud_id,
        estado,
        'Estado actualizado por técnico'
    )

    return redirect('/tecnico/solicitudes')

# =========================
# HISTORIAL
# =========================
@tecnico_bp.route('/historial')
def historial():

    if 'user_id' not in session:
        return redirect('/auth/login')

    if session['rol'] != 'tecnico':
        return redirect('/auth/login')

    historial = Historial.obtener_por_usuario(
        session['user_id']
    )

    return render_template(
        'tecnico/historial.html',
        historial=historial
    )

# =========================
# ESTADÍSTICAS
# =========================
@tecnico_bp.route('/estadisticas')
def estadisticas():

    if 'user_id' not in session:
        return redirect('/auth/login')

    if session['rol'] != 'tecnico':
        return redirect('/auth/login')

    tecnico_id = session['user_id']

    cursor = get_cursor()

    cursor.execute(
        """
        SELECT *
        FROM solicitudes
        WHERE tecnico_id = %s
        """,
        (tecnico_id,)
    )

    solicitudes = cursor.fetchall()

    total = len(solicitudes)

    stats = {
        'pendiente': 0,
        'revision': 0,
        'en_reparacion': 0,
        'finalizado': 0
    }

    atrasadas = 0
    tiempos = []

    for s in solicitudes:

        estado = s['estado']

        if estado in stats:
            stats[estado] += 1

        dias = (
            datetime.now() -
            s['fecha_creacion']
        ).days

        if estado != 'finalizado' and dias > 3:
            atrasadas += 1

        tiempos.append(dias)

    # KPIs
    completadas = stats['finalizado']

    eficiencia = round(
        (completadas / total) * 100,
        1
    ) if total else 0

    en_proceso = total - completadas

    backlog = (
        stats['pendiente'] +
        stats['revision']
    )

    tiempo_promedio = round(
        sum(tiempos) / len(tiempos),
        1
    ) if tiempos else 0

    score = max(
        0,
        100 - (atrasadas * 10)
    )

    # HISTÓRICO
    cursor.execute(
        """
        SELECT
            DATE(fecha_creacion) as fecha,
            COUNT(*) as total

        FROM solicitudes

        WHERE tecnico_id = %s

        GROUP BY DATE(fecha_creacion)

        ORDER BY fecha ASC
        """,
        (tecnico_id,)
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

    cursor.close()

    return render_template(
        'tecnico/estadisticas.html',
        stats=stats,
        total=total,
        eficiencia=eficiencia,
        en_proceso=en_proceso,
        backlog=backlog,
        atrasadas=atrasadas,
        tiempo_promedio=tiempo_promedio,
        score=score,
        fechas_labels=fechas_labels,
        fechas_valores=fechas_valores
    )

# =========================
# PERFIL
# =========================
@tecnico_bp.route('/perfil')
def perfil():

    if 'user_id' not in session:
        return redirect('/auth/login')

    empleado = Empleado.obtener_por_id(
        session['user_id']
    )

    return render_template(
        'tecnico/perfil.html',
        usuario=empleado
    )