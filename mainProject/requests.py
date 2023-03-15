import sqlite3
from datetime import *

def get_db_connection():        # Fonction permettant de se connetcer à la db
      connection = sqlite3.connect('mainProject/database.db')       
      connection.row_factory = sqlite3.Row
      return connection


def getNbrStreetPerCity(connection):    # fonction permettant de récupérer le nombre de rue par ville
    cur = connection.cursor()
    getCity = cur.execute('SELECT code_postal,nom from ville').fetchall() # On récupère le nom et le code postal de la rue

    dict ={} # On initialise un dict vide

    for i in range(len(getCity)):       # On ajoute chaque ville dans le dict
        dict[getCity[i]] = 0

    for i in dict:                      # Pour chaque ville on ajoute 1 quand le code postal de la rue et de la ville sont égaix
        getStreet = cur.execute('SELECT rue_id from rue WHERE code_postal =' + str(i[0]))
        for street in getStreet:
            dict[i] += 1

    return dict                 # On retourne le dict

def getNumberOfCity(connection):            # Fonction permettant de récupérer le nombre de ville présente dans la DB
    cur = connection.cursor()
    getCity = cur.execute('SELECT nom FROM ville').fetchall()       # On récupère le nom de la ville
    return len(getCity)         # On retourne la longueur de la requete

def getCities(connection):          # Fonction permettant de récupérer la liste des villes
    cur = connection.cursor()
    getListCities = cur.execute('SELECT nom FROM ville').fetchall() # On récupère le nom de la ville
    return getListCities            # On retourne la requête

def getNumberOfStreet(connection):  # Fonction permettant de récupérer le nombre de rue présente dans la DB
    cur = connection.cursor()
    getStreet = cur.execute('SELECT nom FROM rue').fetchall()       # On récupère le nom de la rue
    return len(getStreet)       # On retourne la longueur de la requete

def getRoads(connection):       # Fonction permettant de récuprérer la liste des rues
    cur = connection.cursor()
    getListRoads = cur.execute('SELECT nom FROM rue')           # On récupère le nom de la rue
    return getListRoads                 # On retourne la requête

def getNumberOfCyclist(connection):         # Fonction permetttant de récupérer le nombre de cycliste
    dicti = {}  
    cur = connection.cursor()       
    getCity = cur.execute('SELECT code_postal,nom from ville').fetchall()           # On récupère le nom et code postal de chaque ville
    for i in range(len(getCity)):                   # On ajoute chaque ville dans le dictionnaire 
        dicti[getCity[i]] = 0                       
    
    for i in dicti:                         # Pour chaque ville du dictionnaire 
        nbrCyclistPerCity = 0               # On définit le nombre de cylciste par ville à 0
        getStreet = cur.execute('SELECT rue_id FROM rue WHERE code_postal ='+ str(i[0]))                # On récupère chaque rue qui possède le même code postal que la ville
        for street in getStreet:                                                # Pour chaque rue dans la liste
            getNbrCyclistPerStreet = cur.execute('SELECT velo FROM trafic WHERE rue_id ='+str(street[0]))       #On prend le nombre de cylciste
            for nbrCyclist in getNbrCyclistPerStreet:           
                nbrCyclistPerCity = nbrCyclistPerCity + nbrCyclist[0]               # Et on l'ajoute au total des cyclisyes de la ville
        dicti[i] = nbrCyclistPerCity                                        
    
    sortedDict = sorted(dicti.items(), key=lambda x:x[1], reverse=True)             # On trie le dict pour avoir un classement
    convertedDict = dict(sortedDict)

    return convertedDict            # On retourne le dict

def getAllDataForCity(connection):          # Fonction permettant de récupérer toutes les données d'une ville
    dicti = {}
    cur = connection.cursor()
    getCity = cur.execute('SELECT code_postal, nom from ville').fetchall()          # On récupère le nom et code postal de chaque ville
    for city in getCity:
        dicti[city[1]] = [city[0]]                          # On ajoute chaque ville et son code postal dans le dictionnaire 


    for i in dicti:                     #Pour chaque ville dans le dict
        temp = []
        nbrCyclistPerCity = 0
        nbrPassPerCity = 0
        nbrTruckPerCity = 0
        nbrCarPerCity = 0
        getStreet = cur.execute('SELECT rue_id FROM rue WHERE code_postal ='+ str(dicti[i][0]))         # On récupère chaque rue qui possède le même code postal que la ville
        for street in getStreet:                                                                              # Pour chaque rue  
            getNbrCyclistPerStreet = cur.execute('SELECT velo FROM trafic WHERE rue_id ='+str(street[0]))           # On récupère le nombre de cycliste et on les ajoute au total de la ville et on les ajoute dans le dict
            for nbrCyclist in getNbrCyclistPerStreet:
                nbrCyclistPerCity = nbrCyclistPerCity + nbrCyclist[0]
            temp.append(nbrCyclistPerCity)
            getNbrPassPerStreet = cur.execute('SELECT pieton FROM trafic WHERE rue_id ='+str(street[0]))            # On récupère le nombre de piéton et on les ajoute au total de la ville et on les ajoute dans le dict
            for nbrPass in getNbrPassPerStreet:
                nbrPassPerCity = nbrPassPerCity + nbrPass[0]
            temp.append(nbrPassPerCity) 
            getNbrTruckPerStreet = cur.execute('SELECT lourd FROM trafic WHERE rue_id ='+str(street[0]))        # On récupère le nombre de camion et on les ajoute au total de la ville et on les ajoute dans le dict
            for nbrTruck in getNbrTruckPerStreet:
                nbrTruckPerCity = nbrTruckPerCity + nbrTruck[0]
            temp.append(str(nbrTruckPerCity))
            getNbrCarPerStreet = cur.execute('SELECT voiture FROM trafic WHERE rue_id ='+str(street[0]))        # On récupère le nombre de voiture et on les ajoute au total de la ville et on les ajoute dans le dict
            for nbrCar in getNbrCarPerStreet:
                nbrCarPerCity = nbrCarPerCity + nbrCar[0]
            temp.append(str(nbrCarPerCity))
        dicti[i].append(temp)

    return dicti                            # On retourne le dictionnaire possédant toute les valeurs

def getAllDataForStreet(connection):
    dicti = {}
    cur = connection.cursor()
    getStreet = cur.execute('SELECT rue_id,code_postal from rue')

    monday = [0,0,0,0]
    tuesday = [0,0,0,0]
    wednesday = [0,0,0,0]
    thursday = [0,0,0,0]                                        # Problème lors du tri avec les jours, à comprendre et finir!
    friday = [0,0,0,0]
    saturday = [0,0,0,0]
    sunday = [0,0,0,0]


    week = [monday, tuesday, wednesday,thursday, friday, saturday, sunday]

    for street in getStreet:
        dicti[street[0]] = week
    
    for i in dicti:
        getTrafic = cur.execute('SELECT date,lourd,voiture,velo,pieton FROM trafic WHERE rue_id='+str(i)).fetchall()
        for trafic in getTrafic:
            trafic = trafic[0].split('T')
            trafic = trafic[0].split('-')

    return dicti


print(getCities(get_db_connection()))