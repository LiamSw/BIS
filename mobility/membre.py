from flask import (
      Blueprint, flash, g, redirect, render_template, request, url_for
)

bp = Blueprint('membre', __name__)

@bp.route('/Laura')
def Laura():
    return render_template("laura.html")

@bp.route('/Loan')
def Loan():
    return render_template("loan.html")

@bp.route("/Kris")
def Kris():
    return render_template("kris.html")

@bp.route('/nhocq')
def Nicolas():
    return render_template('nhocq.html')

@bp.route('/Liam')
def Liam():
    return render_template('liam.html')
