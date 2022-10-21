from flask import Flask
from flask_cors import CORS
import Routes

app = Flask(__name__)
Routes.init_routes(app)
CORS(app)

@app.route("/api/ping")
def ping():
    return "pong"
