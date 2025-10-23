from flask import Blueprint

views = Blueprint('views', __name__)

@views.route('/')
def root():
    return '<h1>This is home page</h1>'