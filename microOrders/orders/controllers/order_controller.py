from flask import Blueprint, request, jsonify
from orders.models.order_model import Orders
from db.db import db
import requests
import json
import os

order_controller = Blueprint('order_controller', __name__)

# URL del microservicio de productos (se puede sobreescribir con Consul)
PRODUCTS_SERVICE_URL = os.environ.get('PRODUCTS_SERVICE_URL', 'http://192.168.80.3:5003')

def get_products_url():
    """Intenta descubrir microProducts via Consul, si no, usa la URL por defecto."""
    consul_url = os.environ.get('CONSUL_URL', '')
    if consul_url:
        try:
            resp = requests.get(f'{consul_url}/v1/catalog/service/microproducts', timeout=3)
            if resp.status_code == 200 and resp.json():
                service = resp.json()[0]
                addr = service.get('ServiceAddress') or service.get('Address')
                port = service.get('ServicePort')
                return f'http://{addr}:{port}'
        except Exception:
            pass
    return PRODUCTS_SERVICE_URL

@order_controller.route('/api/orders', methods=['GET'])
def get_orders():
    orders = Orders.query.all()
    result = []
    for o in orders:
        result.append({
            'id': o.id,
            'username': o.username,
            'email': o.email,
            'total': o.total,
            'products': json.loads(o.products_json),
            'created_at': o.created_at.strftime('%Y-%m-%d %H:%M:%S')
        })
    return jsonify(result)

@order_controller.route('/api/orders/<int:order_id>', methods=['GET'])
def get_order(order_id):
    o = Orders.query.get_or_404(order_id)
    return jsonify({
        'id': o.id,
        'username': o.username,
        'email': o.email,
        'total': o.total,
        'products': json.loads(o.products_json),
        'created_at': o.created_at.strftime('%Y-%m-%d %H:%M:%S')
    })

@order_controller.route('/api/orders', methods=['POST'])
def create_order():
    data = request.json

    if not data or 'products' not in data:
        return jsonify({'message': 'Bad request: products list required'}), 400

    products_list = data['products']
    user_info = data.get('user', {})
    username = user_info.get('name', 'unknown')
    email = user_info.get('email', 'unknown')

    products_url = get_products_url()
    total = 0
    order_details = []

    for item in products_list:
        product_id = item.get('id')
        qty_requested = item.get('quantity', 0)

        if not product_id or qty_requested <= 0:
            return jsonify({'message': 'Bad request: invalid product or quantity'}), 400

        # Verificar disponibilidad del producto
        try:
            resp = requests.get(f'{products_url}/api/products/{product_id}')
        except Exception:
            return jsonify({'message': 'Error connecting to products service'}), 500

        if resp.status_code == 404:
            return jsonify({'message': f'Product {product_id} not found'}), 404

        product = resp.json()
        available = product['quantity']

        if qty_requested > available:
            return jsonify({
                'message': f'Insufficient inventory for product {product["name"]}. Available: {available}, Requested: {qty_requested}'
            }), 409

        # Calcular subtotal
        subtotal = product['price'] * qty_requested
        total += subtotal
        order_details.append({
            'id': product_id,
            'name': product['name'],
            'price': product['price'],
            'quantity': qty_requested,
            'subtotal': subtotal
        })

    # Actualizar inventario de cada producto
    for item in order_details:
        try:
            resp = requests.get(f'{products_url}/api/products/{item["id"]}')
            current_product = resp.json()
            new_qty = current_product['quantity'] - item['quantity']
            requests.put(f'{products_url}/api/products/{item["id"]}', json={
                'name': current_product['name'],
                'price': current_product['price'],
                'quantity': new_qty
            })
        except Exception:
            return jsonify({'message': 'Error updating product inventory'}), 500

    # Guardar la orden
    new_order = Orders(
        username=username,
        email=email,
        total=total,
        products_json=json.dumps(order_details)
    )
    db.session.add(new_order)
    db.session.commit()

    return jsonify({'message': 'Orden creada exitosamente', 'order_id': new_order.id, 'total': total}), 201

@order_controller.route('/health')
def health():
    return jsonify({'status': 'ok'}), 200
