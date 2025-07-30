from flask_mail import Mail
mail = Mail()

def init_mail(app):
    app.config.update(
        MAIL_SERVER='smtp.gmail.com',
        MAIL_PORT=587,
        MAIL_USE_TLS=True,
        MAIL_USE_SSL=False,
        MAIL_USERNAME='sakshiagarrwal42@gmail.com',
        MAIL_PASSWORD='REMOVED-SEE-ENV',  # App Password from Gmail
        MAIL_DEFAULT_SENDER='sakshiagarrwal42@gmail.com'
    )
    mail.init_app(app)
