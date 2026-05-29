from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from flask_mail import Message
from werkzeug.security import generate_password_hash
from app.services.auth_service import AuthService
from app.extensions import mail
from app.conexion import mysql
import random

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

# =========================
# LOGIN
# =========================
@auth_bp.route('/login',methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        correo = request.form['correo']
        password = request.form['password']

        user = AuthService.login(
            correo,
            password
        )

        # =========================
        # LOGIN EXITOSO
        # =========================
        if user:

            session['user_id'] = user['id']
            session['rol'] = user['rol']

            # REDIRECCIÓN POR ROL
            if user['rol'] == 'admin':

                return redirect(
                    '/admin/dashboard'
                )

            elif user['rol'] == 'tecnico':

                return redirect(
                    '/tecnico/solicitudes'
                )

            else:

                return redirect(
                    '/ciudadano/panel'
                )

        else:

            flash(
                'Credenciales incorrectas'
            )

    return render_template(
        'auth/login.html'
    )


# =========================
# REGISTER
# =========================
@auth_bp.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        data = request.form

        AuthService.registrar(data)

        flash(
            'Cuenta creada correctamente'
        )

        return redirect(
            url_for('auth.login')
        )

    return render_template(
        'auth/register.html'
    )


# =========================
# LOGOUT
# =========================
@auth_bp.route('/logout')
def logout():

    session.clear()

    return redirect(
        url_for('auth.login')
    )


# =========================
# RECUPERAR CONTRASEÑA
# =========================
@auth_bp.route('/recuperar', methods=['GET', 'POST'])
def recuperar():

    if request.method == 'POST':

        correo = request.form['correo']

        # GENERAR CÓDIGO
        codigo = random.randint(
            100000,
            999999
        )

        # GUARDAR EN SESSION
        session[
            'codigo_recuperacion'
        ] = str(codigo)

        session[
            'correo_recuperacion'
        ] = correo

        # CREAR CORREO
        msg = Message(
            'Recuperación de contraseña - ViviendaRest',

            sender='correo@corporativo.com', 

            recipients=[correo]
        )

        msg.body = f'''
            Hola.
            Tu código de recuperación es:

            {codigo}

            No compartas este código con nadie.
            '''

        # ENVIAR
        mail.send(msg)

        flash(
            'Código enviado correctamente'
        )

        # REDIRECCIÓN
        return redirect(
            '/auth/verificar_codigo'
        )

    return render_template(
        'auth/recuperar.html'
    )


# =========================
# VERIFICAR CÓDIGO
# =========================
@auth_bp.route('/verificar_codigo', methods=['GET', 'POST'])
def verificar_codigo():

    if request.method == 'POST':

        codigo = request.form['codigo']

        if codigo == session.get(
            'codigo_recuperacion'
        ):

            return redirect(
                '/auth/nueva_password'
            )

        else:

            flash(
                'Código incorrecto'
            )

    return render_template(
        'auth/verificar_codigo.html'
    )


# =========================
# NUEVA CONTRASEÑA
# =========================
@auth_bp.route('/nueva_password', methods=['GET', 'POST'])
def nueva_password():

    if request.method == 'POST':

        password = request.form[
            'password'
        ]

        password_hash = generate_password_hash(
            password
        )

        correo = session.get(
            'correo_recuperacion'
        )

        cursor = mysql.connection.cursor()

        # ACTUALIZAR USUARIOS
        query_usuarios = """
            UPDATE usuarios
            SET password = %s
            WHERE correo = %s
        """

        cursor.execute(
            query_usuarios,
            (
                password_hash,
                correo
            )
        )

        # ACTUALIZAR EMPLEADOS
        query_empleados = """
            UPDATE empleados
            SET password = %s
            WHERE correo = %s
        """

        cursor.execute(
            query_empleados,
            (
                password_hash,
                correo
            )
        )

        mysql.connection.commit()

        cursor.close()

        # LIMPIAR SESSION
        session.pop(
            'codigo_recuperacion',
            None
        )

        session.pop(
            'correo_recuperacion',
            None
        )

        flash(
            'Contraseña actualizada correctamente'
        )

        return redirect(
            '/auth/login'
        )

    return render_template(
        'auth/nueva_password.html'
    )

# =========================
# POLÍTICA DE DATOS
# =========================
@auth_bp.route('/politica_datos')
def politica_datos():

    return render_template(
        'auth/politica_de_datos.html'
    )