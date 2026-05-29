from flask import Flask, redirect, session
from flask_mail import Mail
from app.config import Config
from app.conexion import mysql
from app.routes.auth_routes import auth_bp
from app.routes.ciudadano_routes import ciudadano_bp
from app.routes.admin_routes import admin_bp
from app.routes.tecnico_routes import tecnico_bp

# =========================
# MAIL
# =========================
mail = Mail()

# =========================
# CREATE APP
# =========================
def create_app():
    app = Flask(__name__)

    # CONFIG
    app.config.from_object(Config)

    # MYSQL
    mysql.init_app(app)

    # MAIL
    mail.init_app(app)

    # BLUEPRINTS
    app.register_blueprint(auth_bp)
    app.register_blueprint(ciudadano_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(tecnico_bp)

    # =========================
    # RUTA PRINCIPAL
    # =========================
    @app.route('/')
    def home():

        if 'user_id' in session:

            if session['rol'] == 'admin':
                return redirect('/admin/dashboard')

            elif session['rol'] == 'tecnico':
                return redirect('/tecnico/dashboard')

            else:
                return redirect('/ciudadano/dashboard')

        return redirect('/auth/login')

    return app