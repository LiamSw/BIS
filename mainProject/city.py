from flask import (
        Blueprint, flash, g, redirect, render_template, request, url_for
)

bp = Blueprint('ville', __name__)

from mainProject.my_requests import *

@bp.route('/Cities/')
def Cities():
    # On récupère les 2 variables transmises par le fichier html et on envoie la liste des villes et rues et toutes les données sur une ville précises
    cityChoice = request.args.get('cityChoice')
    streetChoice = request.args.get('streetChoice')
    return render_template("city.html" ,cityChoice = cityChoice, streetChoice = streetChoice, getData = getAllDataForCity(get_db_connection())[cityChoice], listRoads = getRoads(get_db_connection()))

