import sqlite3

def get_db_connection():
      connection = sqlite3.connect('mainProject/database.db')
      connection.row_factory = sqlite3.Row
      return connection


def getNbrStreetPerCity(connection):
    cur = connection.cursor()
    getCity = cur.execute('SELECT code_postal,nom from ville').fetchall()

    dict ={}

    for i in range(len(getCity)):
        dict[getCity[i]] = 0

    for i in dict:
        getStreet = cur.execute('SELECT rue_id from rue WHERE code_postal =' + str(i[0]))
        for street in getStreet:
            dict[i] += 1

    return dict

def getNumberOfCity(connection):
    cur = connection.cursor()
    getCity = cur.execute('SELECT nom FROM ville').fetchall()
    return len(getCity)

def getCities(connection):
    cur = connection.cursor()
    getListCities = cur.execute('SELECT nom FROM ville').fetchall()
    return getListCities

def getNumberOfStreet(connection):
    cur = connection.cursor()
    getStreet = cur.execute('SELECT nom FROM rue').fetchall()
    return len(getStreet)


def getNumberOfCyclist(connection):
    dicti = {}
    cur = connection.cursor()
    getCity = cur.execute('SELECT code_postal,nom from ville').fetchall()
    for i in range(len(getCity)):
        dicti[getCity[i]] = 0
    
    for i in dicti:
        nbrCyclistPerCity = 0
        getStreet = cur.execute('SELECT rue_id FROM rue WHERE code_postal ='+ str(i[0]))
        for street in getStreet:
            getNbrCyclistPerStreet = cur.execute('SELECT velo FROM trafic WHERE rue_id ='+str(street[0]))
            for nbrCyclist in getNbrCyclistPerStreet:
                nbrCyclistPerCity = nbrCyclistPerCity + nbrCyclist[0]
        dicti[i] = nbrCyclistPerCity
    
    sortedDict = sorted(dicti.items(), key=lambda x:x[1], reverse=True)
    convertedDict = dict(sortedDict)

    return convertedDict
