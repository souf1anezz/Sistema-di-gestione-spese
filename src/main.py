# Sistema di Gestione delle Spese Personali e del Budget

# Moduli che uso nel programma
import sqlite3
from datetime import datetime
import os

# Nome del file del database
NOME_DB = "spese.db"


# Crea il database la prima volta, leggendo lo script SQL
def crea_database():

    # se il database esiste già non faccio niente
    if os.path.exists(NOME_DB):
        return

    # leggo lo script SQL
    with open ("sql/database.sql") as file:
        script = file.read()


    # creo il database ed eseguo lo script
    conn = sqlite3.connect(NOME_DB)
    conn.executescript(script)
    conn.close()


# Modulo 1: aggiunge una nuova categoria
def gestione_categorie():
    nome = input("nome della categoria: ").strip()

    # controllo che il nome non sia vuoto
    if nome == "":
        print("Errore: il nome non può essere vuoto.")
        return
    conn = sqlite3.connect(NOME_DB)

    # controllo se la categoria esiste già
    risultato = conn.execute("SELECT id FROM categorie WHERE nome = ?", (nome,)).fetchone()
    if risultato is not None:
        print("La categoria esiste già.")
        conn.close()
        return

    # inserisco la nuova categoria
    conn.execute("INSERT INTO categorie (nome) VALUES (?)", (nome,))
    conn.commit()
    print("Categoria inserita correttamente.")
    conn.close()


# Modulo 2: inserisce una nuova spesa
def inserisci_spesa():
    data = input ("Data (YYYY-MM-DD): ").strip()


    # controllo che la data sia nel formato giusto
    try:
        datetime.strptime(data, "%Y-%m-%d")
    except ValueError:
        print("Errore: la data deve essere nel formato YYYY-MM-DD.")
        return

    # controllo che l'importo sia un numero
    try:
        importo = float(input("Inserisci limporto: "))
    except ValueError:
        print("Errore: l'importo deve essere un numero.")
        return
    categoria = input("Nome della categoria: ").strip()
    descrizione = input("descrizione (facoltativo): ").strip()

    # l'importo deve essere maggiore di zero
    if importo <= 0:
        print("Errore: l'importo deve essere maggiore di zero.")
        return
    conn = sqlite3.connect(NOME_DB)

    # cerco la categoria e controllo che esista
    risultato = conn.execute("SELECT id FROM categorie WHERE nome = ?", (categoria,)).fetchone()
    if risultato is None:
        print("Errore: la categoria non esiste.")
        conn.close()
        return
    
    categorie_id = risultato [0]

    # inserisco la spesa
    conn.execute("INSERT INTO spese (data, importo, descrizione, categorie_id) VALUES (?, ?, ?, ?)", (data, importo, descrizione, categorie_id))
    conn.commit()
    print("Spesa inserita correttamente.")
    conn.close()

# Report 3: elenco di tutte le spese ordinate per data
def report_elenco_spese():
    conn = sqlite3.connect(NOME_DB)

    # prendo le spese e unisco la tabella delle categorie
    righe = conn.execute("SELECT spese.data, categorie.nome, spese.importo, spese.descrizione FROM spese JOIN categorie ON spese.categorie_id = categorie.id ORDER BY spese.data;").fetchall()
    conn.close()

    # stampo l'intestazione e le righe
    print(f"{'Data':<12}{'Categoria':<14}{'Importo':<10}{'Descrizione'}")
    print("-" * 62)
    for riga in righe:
        print(f"{riga[0]:<12}{riga[1]:<14}{riga[2]:<10.2f}{riga[3]}")


# Modulo 3: imposta il budget mensile di una categoria
def definisci_budget_mensile():

    # controllo che il budget sia un numero
    try:
        importo = float(input("Inserisci il budget: "))
    except ValueError:
        print("Errore: il budget deve essere un numero.")
        return
    mese = input("Mese (YYYY-MM): ").strip()

    # controllo che il mese sia nel formato giusto
    try:
        datetime.strptime(mese, "%Y-%m")
    except ValueError:
        print("Errore: il mese deve essere nel formato YYYY-MM.")
        return
    categoria = input("Nome della categoria: ").strip()

    # il budget deve essere maggiore di zero
    if importo <= 0:
        print("Errore: l'importo deve essere maggiore di zero.")
        return
    conn = sqlite3.connect(NOME_DB)

    # controllo che la categoria esista
    risultato = conn.execute("SELECT id FROM categorie WHERE nome = ?", (categoria, )).fetchone()
    if risultato is None:
        print("Errore: la categoria non esiste.")
        conn.close()
        return
    categorie_id = risultato [0]

    # controllo se c'è già un budget per quel mese e quella categoria
    esiste = conn.execute("SELECT id FROM budget WHERE mese = ? AND categorie_id = ?", (mese, categorie_id)).fetchone()

    # se non c'è lo inserisco, altrimenti lo aggiorno
    if esiste is None:
        conn.execute("INSERT INTO budget (mese, importo, categorie_id) VALUES (?, ?, ?)", (mese, importo, categorie_id))
    else:
        conn.execute("UPDATE budget SET importo = ? WHERE mese = ? AND categorie_id = ?", (importo, mese, categorie_id))

    conn.commit()
    print("Budget mensile salvato correttamente.")
    conn.close()

# Report 1: totale speso per ogni categoria
def report_totale_categorie():
    conn = sqlite3.connect(NOME_DB)

    # sommo le spese di ogni categoria
    righe = conn.execute("SELECT categorie.nome, SUM(spese.importo) FROM spese JOIN categorie ON spese.categorie_id = categorie.id GROUP BY categorie.nome;").fetchall()
    conn.close()

    print("Categoria........Totale Speso")
    for riga in righe:
        print(f"{riga[0]:.<17}{riga[1]:.2f}")


# Report 2: confronto tra spese e budget del mese
def report_spese_vs_budget():
    conn = sqlite3.connect(NOME_DB)

    # prendo tutti i budget
    budget = conn.execute("SELECT budget.mese, categorie.nome, budget.importo, budget.categorie_id FROM budget JOIN categorie ON budget.categorie_id = categorie.id;").fetchall()

    for b in budget:
        mese = b[0]
        categoria = b[1]
        importo_budget = b[2]
        categorie_id = b[3]

        # calcolo quanto ho speso in quel mese per quella categoria
        speso = conn.execute("SELECT SUM(importo) FROM spese WHERE categorie_id = ? AND data LIKE ?",(categorie_id, mese + "%")).fetchone()[0]


        # se non ci sono spese, il totale è 0
        if speso is None:
            speso = 0

        print("Mese:", mese)
        print("Categoria:", categoria)
        print("Budget:", importo_budget)
        print("Speso:", speso)
       

        # controllo se ho superato il budget
        if speso > importo_budget:
            print("Stato: SUPERAMENTO BUDGET")
        else:
            print("Stato: BUDGET RISPETTATO")
        print()
    conn.close()


# Modulo 4: menu dei report
def visualizza_report():
    while True:
        print("---------------------------------------")
        print("MENU DEI REPORT")
        print("---------------------------------------")

        print("1. Totale spese per categoria")
        print("2. Spese mensili vs budget")
        print("3. Elenco completo delle spese ordinate per data")
        print("4. Ritorna al menu principale")

        print ("--------------------------------------")

        scelta = input("Inserisci la tua scelta: ")


        # in base alla scelta chiamo il report
        match scelta:
            case "1":
                report_totale_categorie()
            case "2":
                report_spese_vs_budget()
            case "3":
                report_elenco_spese()
            case "4":
                # torno al menu principale
                return
            case _:
                print("Scelta non valida. Riprovare.")


# Saluta l'utente prima di chiudere
def esci():
    print ("Arrivederci!")
    

# Creo il database se non esiste
crea_database()


# Messaggio di benvenuto
print ("---------------------------------------")
print ("BENVENUTO AL SISTEMA DI SPESE PERSONALE")
print ("---------------------------------------")



# Menu principale: si ripete finché non scelgo 5
while True:
    print ("---------------------------------------")
    print ("SISTEMA SPESE PERSONALI")
    print ("---------------------------------------")

    print ("1. Gestione Categorie")
    print ("2. Inserisci Spesa")
    print ("3. Definisci Budget Mensile")
    print ("4. Visualizza Report")
    print ("5. Esci")

    print ("--------------------------------------")

    scelta = input("Inserisci la tua scelta:  ")


    # chiamo la funzione in base alla scelta
    match scelta:
        case "1":
            gestione_categorie()
        case "2":
            inserisci_spesa()
        case "3":
            definisci_budget_mensile()
        case "4":
            visualizza_report()
        case "5":
            esci()
            # esco dal ciclo e il programma finisce
            break
        case _:
            print("Scelta non valida. Riprovare.")