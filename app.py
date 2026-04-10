from flask import Flask
from flask_jwt_extended import JWTManager
from core.config import settings
from core.database import db_manager
from auth.auth_controller import auth_bp
from user.user_controller import user_bp

app = Flask(__name__)
app.config["SECRET_KEY"] = settings.SECRET_KEY
app.config["JWT_SECRET_KEY"] = settings.SECRET_KEY # On utilise la même clé pour simplifier

# Initialisation JWT
jwt = JWTManager(app)

# Créer les tables
db_manager.create_all()

@app.teardown_appcontext
def shutdown_session(exception=None):
    db_manager.session.remove()

# Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)

@app.route('/')
def hello_world():
    return 'Hello World!'

if __name__ == '__main__':
    app.run(debug=settings.DEBUG, port=settings.PORT)
