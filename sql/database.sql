-- Creazione delle tabella 
CREATE TABLE categorie (
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    nome TEXT NOT NULL UNIQUE COLLATE NOCASE
);

CREATE TABLE spese (
    id  INTEGER PRIMARY KEY AUTOINCREMENT,
    data TEXT NOT NULL,
    importo REAL NOT NULL CHECK (importo > 0),
    descrizione TEXT,
    categorie_id INTEGER NOT NULL,
    FOREIGN KEY (categorie_id) REFERENCES categorie(id)

);

CREATE TABLE budget (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mese TEXT NOT NULL,
    importo REAL NOT NULL CHECK (importo > 0),
    categorie_id INTEGER NOT NULL,
    FOREIGN KEY (categorie_id) REFERENCES categorie(id),
    UNIQUE (mese, categorie_id)
);

-- Creazione di insert

INSERT INTO categorie (nome) VALUES ('Alimentari');
INSERT INTO categorie (nome) VALUES ('Trasporti');
INSERT INTO categorie (nome) VALUES ('Svago');

INSERT INTO spese (data, importo, descrizione, categorie_id) VALUES ('2026-12-17', 27.00, 'cena', 1);
INSERT INTO spese (data, importo, descrizione, categorie_id) VALUES ('2026-12-03', 45.00, 'spesa supermercato', 1);
INSERT INTO spese (data, importo, descrizione, categorie_id) VALUES ('2026-12-10', 2.00, 'biglietto bus', 2);
INSERT INTO spese (data, importo, descrizione, categorie_id) VALUES ('2026-12-14', 15.00, 'Cinema', 3);
INSERT INTO spese (data, importo, descrizione, categorie_id) VALUES ('2026-12-08', 38.50, 'Spesa settimanale', 1);
INSERT INTO spese (data, importo, descrizione, categorie_id) VALUES ('2026-12-20', 35.00, 'Abbonamento mensile', 2);
INSERT INTO spese (data, importo, descrizione, categorie_id) VALUES ('2026-12-05', 22.00, 'Concerto', 3);

INSERT INTO budget (mese, importo, categorie_id) VALUES ('2026-12', 100.00, 1);
INSERT INTO budget (mese, importo, categorie_id) VALUES ('2026-12', 50.00, 2);

