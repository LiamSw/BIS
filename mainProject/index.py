from flask import (
      Blueprint, flash, g, redirect, render_template, request, url_for
)

bp = Blueprint('index', __name__)

from mainProject.requests import *


# Define the routes code
@bp.route('/')
def index():
      return render_template("index.html", citiesList=getCities(get_db_connection()))
