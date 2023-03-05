from flask import (
        Blueprint, flash, g, redirect, render_template, request, url_for
)

bp = Blueprint('prst', __name__)

@bp.route('/Presentation')
def Presentation():
    #lien pour la page de presentation
    return render_template("presentation.html")
