# Simulazione di un processo produttivo nel settore primario

## Project Work

Questo progetto è stato sviluppato nell'ambito del Project Work del Corso di Laurea in Informatica per le Aziende Digitali.

## Descrizione

Il software simula un processo produttivo del settore primario considerando:

- la produzione di grano;
- la produzione di mais;
- la produzione di olive;
- generazione casuale delle rese produttive;
- la gestione delle squadre di raccolta;
- l'assegnazione delle lavorazioni secondo il criterio FIFO (First In, First Out);
- la simulazione del maltempo;
- la trasformazione delle olive;
- il calcolo del Lead Time complessivo del processo.

Il numero delle squadre di raccolta influenza concretamente la pianificazione delle attività. In presenza di più squadre, alcune lavorazioni possono essere eseguite contemporaneamente, mentre la trasformazione delle olive può iniziare soltanto dopo il completamento della relativa raccolta.

## Linguaggio e requisiti

- Python 3
- Nessuna libreria esterna richiesta

Il programma utilizza esclusivamente i moduli `random` e `math`, inclusi nella libreria standard di Python.
## Esecuzione

Scaricare il file `main.py` ed eseguirlo dal terminale con il comando:

```bash
python main.py
```

In alcuni sistemi potrebbe essere necessario utilizzare:

```bash
python3 main.py
```

Il programma genera quattro scenari produttivi e visualizza nel terminale:

- resa e quantità prodotta;
- squadra assegnata;
- giorni di inizio e fine delle lavorazioni;
- eventuale presenza di maltempo;
- tempo complessivo del lotto.

  
## File presenti

- `main.py` → codice sorgente della simulazione.

## Autore

Marco Farinato
