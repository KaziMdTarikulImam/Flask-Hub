import os
from dotenv import load_dotenv
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from utils.models import db
from routes.test_routes import test_routes
from routes.auth_routes import auth_routes


load_dotenv()


def create_app():
    app = Flask(__name__)
    #Flask app configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'default_secret_key')

    #Database configuration
    app.config['SQLALCHEMY_DATABASE_URI'] = (
        f"postgresql://{os.getenv('DB_USER')}:"
        f"{os.getenv('DB_PASSWORD')}@"
        f"{os.getenv('DB_HOST')}:"
        f"{os.getenv('DB_PORT')}/"
        f"{os.getenv('DB_NAME')}"

    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    


    #b.init_app(app)
    #Migrate(app, db)


    #Route registration
    app.register_blueprint(auth_routes)
    app.register_blueprint(test_routes)
    

    return app

app = create_app()

if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5000,debug=True)