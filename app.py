import requests
from flask import Flask
from blueprints.main_blueprint import main_view

app = Flask(__name__)

app.register_blueprint(main_view)

if __name__ == "__main__":
    app.run(debug=True)