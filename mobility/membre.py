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

@app.route("/kris")
def kris():
    return render_template("kris.html")
