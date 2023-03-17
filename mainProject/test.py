import unittest
import sqlite3
from datetime import *


import sys
import os

# On récupère le chemin absolu du dossier contenant le module my_requests.py
module_path = os.path.abspath("/Users/thekm30/Desktop/group-04/mainProject/my_requests.py")

# On ajoute le chemin contenant le module à la liste des chemins Python
sys.path.append(module_path)

# On importe les fonctions du module my_requests.py
from my_requests import get_db_connection, getNbrStreetPerCity

def get_db_connection():  # Fonction permettant de se connetcer à la db
    connection = sqlite3.connect('mainProject/database.db')
    connection.row_factory = sqlite3.Row
    return connection

class TestDBConnection(unittest.TestCase):

    def test_connection(self):
        connection = get_db_connection()
        self.assertIsNotNone(connection)
        connection.close()

class TestGetNbrStreetPerCity(unittest.TestCase):

    def test_nbr_street_per_city(self):
        connection = get_db_connection()
        dict = getNbrStreetPerCity(connection)
        self.assertEqual(len(dict), 3) # Vérifie qu'il y a 10 villes dans le dict
        self.assertNotEqual(len(dict), 4)
unittest.main()