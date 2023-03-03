from flask import (
      Blueprint, flash, g, redirect, render_template, request, url_for
)

bp = Blueprint('index', __name__)

# Define the routes code
@bp.route('/')
def index():
    #users = get_user_list()
    return render_template("index.html")

