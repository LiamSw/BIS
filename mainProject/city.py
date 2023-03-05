from flask import (
        Blueprint, flash, g, redirect, render_template, request, url_for
)

bp = Blueprint('city', __name__)

from mainProject.requests import *

@bp.route('/Cities')
def Statistique():
    return render_template("city.html")

