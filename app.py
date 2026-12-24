from flask import Flask, render_template, request, redirect, url_for, flash, abort
from database.database import init_db, get_db
from routes.dictionary import bp as dictionary_bp
from routes.expressions import bp as expressions_bp
from routes.sources import bp as sources_bp

def create_app(test_config=None):
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY="change-this-secret-key-before-deployment",
        DATABASE=os.environ.get("MYENE_DATABASE", "instance/myene_ia.sqlite3"),
    )
    if test_config:
        app.config.update(test_config)

    @app.before_request
    def ensure_database():
        init_db(app.config["DATABASE"])

    @app.route("/")
    def index():
        db = get_db(app.config["DATABASE"])
        stats = {
            "words": db.execute("SELECT COUNT(*) FROM dictionary_entries WHERE status='published'").fetchone()[0],
            "expressions": db.execute("SELECT COUNT(*) FROM expressions WHERE status='published'").fetchone()[0],
            "sources": db.execute("SELECT COUNT(*) FROM sources").fetchone()[0],
        }
        return render_template("index.html", stats=stats)

    app.register_blueprint(dictionary_bp)
    app.register_blueprint(expressions_bp)
    app.register_blueprint(sources_bp)

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("404.html"), 404

    return app

import os
app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
