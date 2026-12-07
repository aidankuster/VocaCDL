import requests
from flask import Flask
from blueprints.main_blueprint import main_view
from blueprints.api_blueprint import api_view

app = Flask(__name__)

app.register_blueprint(main_view)
app.register_blueprint(api_view)

if __name__ == "__main__":
    app.run(debug=False)