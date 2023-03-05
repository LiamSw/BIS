from flask import (
        Blueprint, flash, g, redirect, render_template, request, url_for
)

bp = Blueprint('dero', __name__)

@bp.route('/deroule')
def Deroule():
    #lien pour la page de presentation
    return render_template("deroule.html")