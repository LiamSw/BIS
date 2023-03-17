from flask import (
        Blueprint, flash, g, redirect, render_template, request, url_for
)

bp = Blueprint('stats', __name__)

from mainProject.my_requests import *

@bp.route('/Statistique')
def Statistique():
    # On envoie au fichier stattistique.html, le nombre de rue par ville, le nombre de rue et de ville et le classement des cylistes
    return render_template("statistique.html", nbrStreetPerCity=getNbrStreetPerCity(get_db_connection()), nbrCity=getNumberOfCity(get_db_connection()), nbrStreet=getNumberOfStreet(get_db_connection()), nbrCyclist=getNumberOfCyclist(get_db_connection()), test= list(getNumberOfCyclist(get_db_connection())))


