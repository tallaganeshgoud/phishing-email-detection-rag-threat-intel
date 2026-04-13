from flask import Flask
from dotenv import load_dotenv
import os

load_dotenv()

def create_app():
    app = Flask(__name__)

    # Load API keys
    app.config["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
    app.config["OTX_API_KEY"] = os.getenv("OTX_API_KEY")

    # Register routes (main.py)
    from app.routes.main import main_bp
    app.register_blueprint(main_bp)

    return app
