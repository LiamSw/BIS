from flask import (
      Blueprint, flash, g, redirect, render_template, request, url_for
)
from werkzeug.exceptions import abort

from mobility.db import get_db

bp = Blueprint('user', __name__)

# Define the routes code
@bp.route('/')
def user_list():
    db = get_db()
    users = db.execute('SELECT * FROM users ORDER BY username')
    return render_template("base.html", users=users)

@bp.route("/create", methods=["POST"])
def user_create():
    db = get_db()
    if not len(db.execute('SELECT * FROM users WHERE email=?', request.form["email"]).fetchall()):
        db.execute("INSERT INTO users(username, email) VALUES(?, ?)" , (request.form["username"], request.form["email"]))
        db.commit()
    return redirect(url_for("user.user_list"))

@bp.route("/delete/<int:id>")
def user_delete(id):
    db = get_db()
    print(id)
    print(type(id))
    db.execute("DELETE FROM users WHERE id=?", (id,))
    db.commit()
    return redirect(url_for("user.user_list"))

