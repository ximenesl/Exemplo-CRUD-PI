from flask import Flask
from flask_cors import CORS
from database import init_db
from routes.auth_routes import auth_bp
from routes.item_routes import items_bp

app = Flask(__name__)
CORS(app)

# Inicializa o banco
init_db()

# Registra as "plantas" (Blueprints) das rotas
app.register_blueprint(auth_bp)
app.register_blueprint(items_bp)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)