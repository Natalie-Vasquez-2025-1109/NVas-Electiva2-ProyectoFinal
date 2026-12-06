import os

from flask import Flask, jsonify, render_template

app = Flask(__name__)

VERSION = os.environ.get("APP_VERSION", "local")


def build_greeting(name="Mundo"):
    return f"¡Hola {name}!"


@app.get("/")
def index():
    return render_template(
        "index.html",
        greeting=build_greeting(),
        version=VERSION[:7],
    )


@app.get("/health")
def health():
    return jsonify(status="ok", version=VERSION)


@app.errorhandler(404)
def not_found(_error):
    return "Página no encontrada", 404
