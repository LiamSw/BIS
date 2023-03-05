import sqlite3


def generateDB():
    connection = sqlite3.connect('mainProject/database.db')

    with open('mainProject/dataBase.sql') as f:
        connection.executescript(f.read())


        
    cur = connection.cursor()

    with open('mainProject/ugly_csv.csv') as file:
        next(file)
        for line in file:
            line = line.split(',')
            for value in line:
                cur.execute('INSERT OR IGNORE INTO ville(code_postal, nom, population) VALUES (?,?,?)', (line[1], line[0], 0))
                cur.execute('INSERT OR IGNORE INTO rue(rue_id, nom, code_postal) VALUES (?,?,?)', (line[3], line[2], line[1]))
                cur.execute('INSERT OR IGNORE INTO trafic(rue_id,date,lourd,voiture,velo,pieton,v85) VALUES (?,?,?,?,?,?,?)', (line[3], line[4], line[5], line[6], line[7], line[8], line[11]))
                cur.execute('INSERT OR IGNORE INTO vitesse(rue_id, date, tranche_de_vitesse,proportion) VALUES (?,?,?,?)', (line[3], line[4], line[9], line[10]))


    connection.commit()
    connection.close()