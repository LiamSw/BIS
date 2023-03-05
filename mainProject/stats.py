from flask import (
        Blueprint, flash, g, redirect, render_template, request, url_for
)

bp = Blueprint('stats', __name__)

@bp.route('/Statistique')
def Statistique():
    #lien pour la page des statistiques
    return render_template("statistique.html")

