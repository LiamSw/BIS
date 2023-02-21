from flask import Flask
from flask import render_template
app = Flask(__name__)

@app.route('/page.html')
def page():
    """
    retourne le contenu de la page page.html
    """
    return render_template("page.html")