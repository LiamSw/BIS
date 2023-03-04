"""""

import sqlite3

db = sqlite3.connect("dataBase.sql")

ville = 
#ce qu'on va donner comme information qu'on recherche.
res = db.execute("SELECT code_postale FROM ville")
res = db.execute("SELECT nom FROM code_postale") 
data = res.fetchall()
k = len(data)
nbre_de_rue = 0

#fouiller dans la base de données
for i in range(k):
    #reprendre a un par un par le numero de la database
    if data[i][0] == city:
        # vérifie que c'est la ville qu'on recherche
        for r in data[2]:
            # la base de données reprend le nom_de_la_rue
            b = len(l)
            value = False
            count = 0
            if j in range(b):
                #reprendre chaque nbre pour voir si il y a une correspondance à la ville
                if l[j] == r:
                    #si il est dedans, on dira que celui-ci est vrai
                    value = True
                    count += 1
                else:
                    count += 1
                if count == b and value == False:
                    nbre_de_rue += 1
                elif count == b and value == True:
                    pass
                print("Il y a", nbre_de_rue, "de rues dans la ville de", city )

""""

                
                    

                 
res = db.execute("SELECT ville FROM ville")
-------------------
#Ce qu'on demande avec une ville avec le nombre de rue
ville = input("nom de la ville")   
#On demande la ville a l'utilisateur
res = db.execute("SELECT code_postale FROM ville")
#On recherche la ville
res = db.execute("SELECT COUNT(DISTINCT nom) FROM code_postale")
data = res.fetchall()
--------------------
#Ce qu'on demande avec ville, avec les vélos en fonctions de la population
res = db.execute("SELECT code_postale FROM ville")
t = db.execute("SELECT rue_id FROM rue")

SELECT SUM(velo) AS velo_total
FROM trafic
WHERE rue_id = t
k = db.execute("SELECT pop FROM ville")

b = velo_total // k
-------------------

