from flask import (
      Blueprint, flash, g, redirect, render_template, request, url_for, session
)

bp = Blueprint('index', __name__)

from mainProject.requests import *
from mainProject.init_db import *


# Define the routes code
@bp.route('/')
def index():
      return render_template("index.html", citiesList=getCities(get_db_connection())) #On envoie la liste des villes vers le fichier html pour afficher la liste
