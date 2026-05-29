class Config:
    SECRET_KEY = "super_secret_key"

    # Configuración MySQL
    MYSQL_HOST = "HOST"
    MYSQL_USER = "USER"
    MYSQL_PASSWORD = "PASSWORD" 
    MYSQL_DB = "NAMEDB"

    # Configuración subida 
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB

    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = 'USERNAME@'
    MAIL_PASSWORD = 'PASSWORD'