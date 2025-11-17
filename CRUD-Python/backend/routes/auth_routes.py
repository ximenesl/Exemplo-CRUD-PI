from flask import Blueprint, request, jsonify
import bcrypt
import jwt
import datetime
from database import get_db_connection
from config import SECRET_KEY

# Define o Blueprint (o "mini-app" de autenticação)
auth_bp = Blueprint('auth', __name__)

# --- ROTA DE REGISTRO (Corrigida) ---
# ATENÇÃO: Usamos @auth_bp.route, e NÃO @app.route
@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    email = data.get('email')
    senha = data.get('senha')

    # Criptografar senha
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(senha.encode('utf-8'), salt)

    try:
        conn = get_db_connection()
        conn.execute("INSERT INTO users (email, senha) VALUES (?, ?)", (email, hashed))
        conn.commit()
        conn.close()
        return jsonify({'status': 'ok'})
    except Exception as e:
        # Captura erro de banco (ex: email duplicado)
        return jsonify({'error': 'Erro ao registrar (Email já existe?)'}), 400

# --- ROTA DE LOGIN ---
@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    senha = data.get('senha')

    conn = get_db_connection()
    user = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    conn.close()

    # Verifica se usuário existe
    if not user:
        return jsonify({'error': 'Usuário não encontrado'}), 400
    
    # Verifica senha (converte para bytes se necessário)
    stored_pass = user['senha']
    if isinstance(stored_pass, str):
        stored_pass = stored_pass.encode('utf-8')

    if bcrypt.checkpw(senha.encode('utf-8'), stored_pass):
        token = jwt.encode({
            'id': user['id'],
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
        }, SECRET_KEY, algorithm="HS256")
        return jsonify({'token': token})
    
    return jsonify({'error': 'Senha incorreta'}), 400