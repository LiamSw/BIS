from flask import (
        Blueprint, flash, g, redirect, render_template, request, url_for
)

bp = Blueprint('ville', __name__)

from mainProject.requests import *

@bp.route('/Cities')
def Cities():
    return render_template("city.html")

