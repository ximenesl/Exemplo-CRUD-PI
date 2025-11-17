from flask import Blueprint, request, jsonify
from database import get_db_connection
from middleware import verificar_token

# Define o Blueprint (o "mini-app" de itens)
items_bp = Blueprint('items', __name__)

# 1. Listar (Read)
# USE @items_bp.route, NÃO @app.route
@items_bp.route('/items', methods=['GET'])
@verificar_token
def get_items():
    conn = get_db_connection()
    items = conn.execute("SELECT * FROM items").fetchall()
    conn.close()
    return jsonify([dict(ix) for ix in items])

# 2. Adicionar (Create)
@items_bp.route('/items', methods=['POST'])
@verificar_token
def add_item():
    data = request.get_json()
    name = data.get('name')
    
    conn = get_db_connection()
    conn.execute("INSERT INTO items (name) VALUES (?)", (name,))
    conn.commit()
    conn.close()
    return jsonify({'status': 'ok'})

# 3. Editar (Update)
@items_bp.route('/items/<int:id>', methods=['PUT'])
@verificar_token
def update_item(id):
    data = request.get_json()
    new_name = data.get('name')
    
    conn = get_db_connection()
    conn.execute("UPDATE items SET name = ? WHERE id = ?", (new_name, id))
    conn.commit()
    conn.close()
    return jsonify({'status': 'updated'})

# 4. Deletar (Delete)
@items_bp.route('/items/<int:id>', methods=['DELETE'])
@verificar_token
def delete_item(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM items WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return jsonify({'status': 'deleted'})