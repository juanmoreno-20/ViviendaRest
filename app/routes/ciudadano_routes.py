from flask import Blueprint, render_template, request, redirect, session, send_file
from app.conexion import get_cursor
from app.services.solicitud_service import SolicitudService
from app.services.evidencia_service import EvidenciaService
from app.models.solicitud_model import Solicitud
from app.models.evidencia_model import Evidencia
from app.conexion import mysql
import io

ciudadano_bp = Blueprint('ciudadano', __name__, url_prefix='/ciudadano')

# =========================
# PANEL PRINCIPAL
# =========================
@ciudadano_bp.route('/panel')
def dashboard():

    if 'user_id' not in session:
        return redirect('/auth/login')

    return render_template('ciudadano/panel.html')

# =========================
# CREAR SOLICITUD
# =========================
@ciudadano_bp.route('/crear', methods=['GET', 'POST'])
def crear_solicitud():

    if 'user_id' not in session:
        return redirect('/auth/login')

    if request.method == 'POST':

        titulo = request.form['titulo']
        descripcion = request.form['descripcion']
        direccion = request.form['direccion']
        barrio = request.form['barrio']

        # CREAR SOLICITUD
        solicitud_id = Solicitud.crear(
            session['user_id'],
            titulo,
            descripcion,
            direccion,
            barrio
        )

        # GUARDAR EVIDENCIAS
        archivos = request.files.getlist('evidencias')
        EvidenciaService.guardar_multiples(solicitud_id, archivos)

        return redirect('/ciudadano/mis_solicitudes')

    return render_template('ciudadano/crear_solicitud.html')

# =========================
# VER SOLICITUDES
# =========================
@ciudadano_bp.route('/mis_solicitudes')
def mis_solicitudes():

    usuario_id = session['user_id']

    solicitudes = Solicitud.obtener_por_usuario(usuario_id)

    # AGREGAR IMÁGENES
    for s in solicitudes:
        s['imagenes'] = Evidencia.obtener_por_solicitud(s['id'])

    return render_template(
        'ciudadano/mis_solicitudes.html',
        solicitudes=solicitudes
    )

# =========================
# OBTENER IMAGEN
# =========================
@ciudadano_bp.route('/imagen/<int:id>')
def obtener_imagen(id):

    cursor = get_cursor()

    query = """
        SELECT imagen, tipo_mime
        FROM evidencias
        WHERE id = %s
    """

    cursor.execute(query, (id,))
    data = cursor.fetchone()

    cursor.close()

    if data and data['imagen']:

        return send_file(
            io.BytesIO(data['imagen']),
            mimetype=data['tipo_mime']
        )

    return "Imagen no encontrada", 404

# =========================
# PERFIL
# =========================
@ciudadano_bp.route('/perfil', methods=['GET', 'POST'])
def perfil():

    if 'user_id' not in session:
        return redirect('/auth/login')

    cursor = get_cursor()

    # ACTUALIZAR DATOS
    if request.method == 'POST':

        nombre = request.form['nombre']
        apellido = request.form['apellido']
        correo = request.form['correo']

        query = """
            UPDATE usuarios
            SET nombre=%s,
                apellido=%s,
                correo=%s
            WHERE id=%s
        """

        cursor.execute(query, (
            nombre,
            apellido,
            correo,
            session['user_id']
        ))

        mysql.connection.commit()

    # OBTENER USUARIO
    query = "SELECT * FROM usuarios WHERE id=%s"

    cursor.execute(query, (session['user_id'],))

    usuario = cursor.fetchone()

    # ESTADÍSTICAS
    query = """
        SELECT estado, COUNT(*) as total
        FROM solicitudes
        WHERE usuario_id=%s
        GROUP BY estado
    """

    cursor.execute(query, (session['user_id'],))

    stats = cursor.fetchall()

    total = 0
    finalizadas = 0
    proceso = 0

    for s in stats:

        total += s['total']

        if s['estado'] == 'finalizado':
            finalizadas = s['total']

        if s['estado'] in ['revision', 'en_reparacion']:
            proceso += s['total']

    cursor.close()

    return render_template(
        'ciudadano/perfil.html',
        usuario=usuario,
        total=total,
        finalizadas=finalizadas,
        proceso=proceso
    )