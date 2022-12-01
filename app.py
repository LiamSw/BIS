import os
from flask import Flask, request, redirect, url_for, render_template
from flask_sqlalchemy import SQLAlchemy


# Init the Flask app
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("SQLALCHEMY_DATABASE_URI")
db = SQLAlchemy(app)


# Define sqlalchemy models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(100))


# Init database if tables do not exist
with app.app_context():
    db.create_all()


# Define the routes code
@app.route("/")
def user_list():
    users = db.session.execute(db.select(User).order_by(User.username)).scalars()
    return render_template("base.html", users=users)


@app.route("/create", methods=["POST"])
def user_create():
    user = User(username=request.form["username"], email=request.form["email"])
    db.session.add(user)
    db.session.commit()
    return redirect(url_for("user_list"))


@app.route("/delete/<int:id>")
def user_delete(id):
    user = db.get_or_404(User, id)
    db.session.delete(user)
    db.session.commit()
    return redirect(url_for("user_list"))


# Standalone dev execution
if __name__ == '__main__':
    app.run(host="0.0.0.0")
