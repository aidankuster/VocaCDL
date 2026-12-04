from flask import Blueprint, render_template

main_view = Blueprint('main', __name__)

@main_view.route('/')
def main():
    return render_template('index.html')