from flask import Blueprint
from .traffic_routes import traffic_routes

# Initializing Blueprints
auth_routes = Blueprint('auth_routes', __name__)
user_routes = Blueprint('user_routes', __name__)
traffic_routed = Blueprint('traffic', __name__)  # Initialize traffic blueprint

from routes import auth_routes_file, user_routes_file, traffic_routes

def register_blueprints(app):
    app.register_blueprint(auth_routes, url_prefix='/')
    app.register_blueprint(user_routes, url_prefix='/')
    app.register_blueprint(traffic_routed, url_prefix='/traffic')  # Register traffic routes with a specific prefix

