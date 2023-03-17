import unittest
import sqlite3
from datetime import *

import sys
sys.path.append("/Users/thekm30/Desktop/group-04/mainProject/my_requests.py") # Ajouter le chemin complet du dossier contenant le module requests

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
        self.assertEqual(dict[('4000', 'Liege')], 5) # Vérifie qu'il y a 4 rues dans Lyon 1er avec code postal 69001
        self.assertEqual(dict[('1000', 'Bruxelles')], 5) # Vérifie qu'il y a 2 rues dans Lyon 2ème avec code postal 69002
        # Ajouter d'autres assertions pour tester les autres villes