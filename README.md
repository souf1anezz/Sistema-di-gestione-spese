# Sistema di Gestione delle Spese Personali e del Budget

Questo è il mio progetto per l'elaborato del corso di Fondamenti di Informatica. È un programma da terminale fatto in Python che salva i dati in un database SQLite. Serve per segnare le spese, metterle in categorie e vedere se si supera il budget del mese.

## Requisiti

Serve Python 3.10 o più recente, perché uso il match/case che nelle versioni vecchie non c'è. Non bisogna installare nessuna libreria, uso solo sqlite3, datetime e os che sono già in Python.

## Come si avvia

Bisogna aprire il terminale nella cartella del progetto e scrivere python3 src/main.py

La prima volta il programma crea da solo il database spese.db leggendo il file sql/database.sql, dove ci sono anche dei dati di esempio. Per ricominciare da zero basta cancellare il file spese.db.

## File del progetto

In src c'è main.py con il programma, in sql c'è database.sql con le tabelle e i dati di esempio, in demo c'è il video che fa vedere come funziona.

## Cosa fa

Dal menu principale si può:

1. Gestione Categorie: aggiungere una categoria. Non può essere vuota e non può esistere già, e le maiuscole non contano.
2. Inserisci Spesa: inserire data (AAAA-MM-GG), importo, categoria e una descrizione facoltativa. L'importo deve essere maggiore di zero e la categoria deve già esistere.
3. Definisci Budget Mensile: scegliere il budget di una categoria per un mese (AAAA-MM). Se c'era già lo aggiorna.
4. Visualizza Report: ci sono tre report, cioè il totale per categoria, le spese del mese confrontate col budget (con la scritta SUPERAMENTO BUDGET se si sfora) e l'elenco di tutte le spese in ordine di data.
5. Esci: chiude il programma.