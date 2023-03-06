import os
from flask import Flask
from mainProject.init_db import generateDB

def create_app(test_config=None):
    # create and configure the app
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY='dev',
    )

    generateDB()    # On initilise la DB quand le site se charge

    from . import index
    app.register_blueprint(index.bp)
    app.add_url_rule('/', endpoint='index')

    # a simple page that says hello
    @app.route('/hello')
    def hello():
        return 'Hello, World!'

    from . import prst
    app.register_blueprint(prst.bp)
     
    from . import stats
    app.register_blueprint(stats.bp)

    from . import dero
    app.register_blueprint(dero.bp)

    from . import city
    app.register_blueprint(city.bp)

    return app