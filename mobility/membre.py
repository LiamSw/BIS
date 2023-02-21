from flask import (
      Blueprint, flash, g, redirect, render_template, request, url_for
)

dp = Blueprint('membre', __name__)

@dp.route('/Laura')
def Laura():
    return render_template("laura.html")

@dp.route('/Loan')
def Loan():
    return render_template("loan.html")