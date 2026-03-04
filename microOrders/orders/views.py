from flask import Flask
from orders.controllers.order_controller import order_controller
from db.db import db
from flask_cors import CORS
from consul_config import register_with_consul

app = Flask(__name__)
app.secret_key = 'secret123'
app.config.from_object('config.Config')
db.init_app(app)

app.register_blueprint(order_controller)
CORS(app, supports_credentials=True)

# Registrar en Consul al iniciar
with app.app_context():
    register_with_consul()

if __name__ == '__main__':
    app.run()
