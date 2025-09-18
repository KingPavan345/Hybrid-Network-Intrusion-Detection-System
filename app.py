from flask import Flask, render_template, redirect, url_for, session  # Import render_template here
from config import SECRET_KEY
from routes import auth_routes, user_routes, traffic_routes
from routes import register_blueprints  # Import the function to register blueprints

def create_app():
    app = Flask(__name__)
    app.secret_key = SECRET_KEY

    # Register all blueprints
    app.register_blueprint(auth_routes)
    app.register_blueprint(user_routes)
    app.register_blueprint(traffic_routes, url_prefix='/traffic')
    #register_blueprints(app)
    print("Registered blueprints:", [str(rule) for rule in app.url_map.iter_rules()])
    #print(app.url_map)
    @app.route('/')
    def home():

        return render_template('Home.html')

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)