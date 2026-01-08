from flask import Flask
from config import Config
from models import db
from flask_login import LoginManager
from models.user import User
from controllers.auth_controller import auth_bp
from controllers.calendar_controller import calendar_bp
from flask_mail import Mail

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "auth.login"

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

mail = Mail(app)

app.register_blueprint(auth_bp)
app.register_blueprint(calendar_bp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

