from flask import Flask, render_template

from config import Config
from extensions import db, migrate
from routes.clients import clients_bp
from routes.quotes import quotes_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    app.register_blueprint(clients_bp)
    app.register_blueprint(quotes_bp)

    @app.route("/")
    def index():
        return render_template("index.html")
    
    @app.route("/health")
    def health():
        return {
            "status": "ok",
            "application": "QuoteFlow"
        }, 200

    return app


app = create_app()


if __name__ == "__main__":
    app.run()