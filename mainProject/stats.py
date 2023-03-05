from flask import (
        Blueprint, flash, g, redirect, render_template, request, url_for
)

bp = Blueprint('stats', __name__)

from mainProject.requests import *

@bp.route('/Statistique')
def Statistique():
    return render_template("statistique.html", nbrStreetPerCity=getNbrStreetPerCity(get_db_connection()), nbrCity=getNumberOfCity(get_db_connection()), nbrStreet=getNumberOfStreet(get_db_connection()), nbrCyclist=getNumberOfCyclist(get_db_connection()))


