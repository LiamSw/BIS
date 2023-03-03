CREATE TABLE IF NOT EXISTS ville (
    code_postal INT PRIMARY KEY NOT NULL,
    nom TEXT NOT NULL,
    population INT NOT NULL
);

CREATE TABLE IF NOT EXISTS rue (
    rue_id INT PRIMARY KEY NOT NULL,
    nom TEXT NOT NULL,
    code_postal INT NOT NULL,
    FOREIGN KEY (code_postal) REFERENCES ville(code_postal)
);


CREATE TABLE IF NOT EXISTS trafic (
    rue_id INT PRIMARY_KEY NOT NULL,
    date DATE NOT NULL,
    lourd INT NOT NULL,
    voiture INT NOT NULL,
    velo INT NOT NULL,
    pieton INT NOT NULL,
    v85 REAL,
    PRIMARY KEY(rue_id,date ),
    FOREIGN KEY (rue_id) REFERENCES rue(rue_id)
);

CREATE TABLE IF NOT EXISTS vitesse (
   rue_id INT NOT NULL,
   date DATE NOT NULL,
   tranche_de_vitesse INT NOT NULL,
   proportion REAL NOT NULL,
   PRIMARY KEY(rue_id, date, tranche_de_vitesse ),
   FOREIGN KEY (rue_id) REFERENCES rue(rue_id)
);