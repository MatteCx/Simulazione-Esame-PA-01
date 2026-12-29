# Programmazione Avanzata — Simulazione d'Esame Ex-Novo #01-bis

## Rete di Voli per Compagnia Aerea e Ricerca Tour Ottimo

**Durata consigliata**: 2 ore (120 minuti)  
**Database**: `flightdelays_reduced.sql` (schema `flightdelays_reduced`)  
**Compatibilità UI**: Flet `>= 1.0.4` (`ft.run(main)`, `ft.Button(content=...)`)  
**Nota di setup**: verifica credenziali e porta (`3306` in locale o `3309` in laboratorio) in `database/connector.cnf`.

---

## Descrizione del Database

Il database `flightdelays_reduced` contiene:
- `airlines` (`ID`, `IATA_CODE`, `AIRLINE`)
- `airports` (`ID`, `IATA_CODE`, `AIRPORT`, `CITY`, `STATE`, `COUNTRY`, `LATITUDE`, `LONGITUDE`, `TIMEZONE_OFFSET`)
- `flights` (`ID`, `AIRLINE_ID`, `FLIGHT_NUMBER`, `TAIL_NUMBER`, `ORIGIN_AIRPORT_ID`, `DESTINATION_AIRPORT_ID`, `SCHEDULED_DEPARTURE_DATE`, `DEPARTURE_DELAY`, `ELAPSED_TIME`, `DISTANCE`, `ARRIVAL_DATE`, `ARRIVAL_DELAY`)

---

## Parte 1 (fino a 21 punti)

Si vuole realizzare un'applicazione Python (architettura MVC con interfaccia Flet già predisposta in `UI/view.py`) per analizzare la rete delle rotte operate da una specifica compagnia aerea.

### 1.1 Popolamento Iniziale e Costruzione del Grafo (`Crea Grafo`)
1. All'avvio dell'applicazione, popolare il menu a tendina **`Compagnia Aerea`** (`ddAirline`) con tutte le compagnie presenti nella tabella `airlines`, ordinate alfabeticamente per nome (`AIRLINE`).
2. L'utente seleziona una **`Compagnia Aerea`** e inserisce una **`Distanza Minima (D_min)`** (intero `>= 0`, in miglia).
   - Se nessuna compagnia è selezionata (`None`) oppure `D_min` è vuoto, non intero o `< 0`, mostrare un messaggio di errore tramite `self._view.show_alert(...)` senza crash.
3. Alla pressione di **`Crea Grafo`**, costruire un **grafo semplice, orientato e pesato** (`nx.DiGraph`) così definito:
   - Considerare esclusivamente i voli della compagnia selezionata con `DISTANCE >= D_min` e `ORIGIN_AIRPORT_ID <> DESTINATION_AIRPORT_ID`.
   - **Archi orientati `(u -> v)`**: esiste un arco da `u` a `v` se esiste almeno un volo filtrato da `u` verso `v`. Ogni arco memorizza:
     - `weight`: **durata media del volo (`AVG(ELAPSED_TIME)`)** in minuti su quella tratta orientata;
     - `n_voli`: numero totale di voli filtrati della compagnia da `u` verso `v`.
   - **Vertici**: tutti gli aeroporti (`Airport`) che compaiono come origine o destinazione di almeno un arco del grafo.
4. Stampare in `txt_result` (ripulita a ogni esecuzione):
   - Numero di vertici e numero di archi del grafo.
   - I **5 aeroporti "hub" con grado uscente (`out_degree`) più elevato**, ordinati per `out_degree` decrescente e, a parità, per `IATA_CODE` crescente (`IATA_CODE - Nome (Stato) | Rotte in uscita: ...`).
5. Abilitare i controlli successivi (`ddStartAirport`, `btnReachable`, `txtNumLegs`, `txtMaxTime`, `btnSearchTour`) e popolare **`Aeroporto Partenza`** con tutti i nodi del grafo, ordinati alfabeticamente per `IATA_CODE`.
   - *Attenzione*: ricreando il grafo con un'altra compagnia o un altro `D_min`, il grafo, le mappe interne e le opzioni del dropdown `ddStartAirport` devono essere completamente ripuliti (nessun duplicato o selezione residua).

### 1.2 Analisi Raggiungibilità (`Aeroporti Raggiungibili`)
1. L'utente seleziona un **`Aeroporto Partenza`** dal dropdown (se `None` → `show_alert`).
2. Alla pressione di **`Aeroporti Raggiungibili`**, pulire `txt_result` e visualizzare:
   - Il **numero totale di aeroporti raggiungibili** da `Aeroporto Partenza` seguendo gli archi orientati (escluso l'aeroporto di partenza stesso).
   - Il numero e l'elenco degli aeroporti **direttamente raggiungibili (successori diretti)**, ordinati per **durata media (`weight`) crescente** e, a parità di durata, per `IATA_CODE` crescente, indicando `IATA_CODE - Nome (Stato) | Durata media: ... min | Voli: ...`.

---

## Parte 2 (fino a 30 punti)

### 2.1 Ricerca Ricorsiva del Tour Ottimo (`Cerca Tour Ottimo`)
1. L'utente seleziona/inserisce:
   - **`Aeroporto Partenza`** dal dropdown (obbligatorio);
   - **`Numero Tratte (K)`**: intero compreso tra `2` e `5` inclusi (`2 <= K <= 5`);
   - **`Tempo Max Volo (T_max)`**: numero reale positivo (`float > 0`, espresso in minuti).
   - Validare tutti gli input tramite `self._view.show_alert(...)`.
2. Implementare un **algoritmo ricorsivo (backtracking)** per trovare il **cammino semplice** (nessun aeroporto visitato più di una volta) che parte da `Aeroporto Partenza` e rispetta **tutti** i seguenti vincoli:
   1. **Lunghezza esatta**: effettua **esattamente `K` tratte** orientate (visitando quindi `K + 1` aeroporti distinti).
   2. **Vincolo di tempo**: la somma delle durate medie (`weight`) delle `K` tratte è **`<= T_max`**.
   3. **Cambio di Stato a ogni tratta**: nessuna tratta del tour può collegare due aeroporti appartenenti allo stesso Stato (`u.state != v.state`).
3. **Funzione obiettivo**: tra tutti i tour ammissibili, **massimizzare il numero totale di voli (`n_voli`)** delle `K` tratte percorse.
4. **Output in UI**:
   - Se esiste una soluzione ammissibile, stampare:
     - ciascuna delle `K` tratte (`u -> v | Durata: ... min | Voli: ...`);
     - la durata complessiva del tour (2 decimali) e il numero totale di voli.
   - Se **non esiste alcun tour ammissibile**, mostrare un messaggio chiaro in UI senza alcun crash.
   - Eseguire ricerche successive con parametri diversi deve sempre produrre risultati corretti (reset completo dello stato ottimo).

---

## Valori di Riferimento per Autoverifica (3 Checkpoint)

### Test 1 — `JetBlue Airways` (`B6`), `D_min = 600`
- **Grafo**: `47` nodi, `113` archi.
- **Top 5 hub (`out_degree`)**:
  1. `JFK` (NY) — `21`
  2. `BOS` (MA) — `17`
  3. `FLL` (FL) — `10`
  4. `MCO` (FL) — `9`
  5. `LGA` (NY) — `5`
- **Raggiungibili da `JFK`**: `39` aeroporti raggiungibili, `21` diretti; primi 5 diretti più veloci:
  1. `CHS` — `140.00 min` | Voli: `1`
  2. `SAV` — `143.50 min` | Voli: `2`
  3. `ORD` — `161.00 min` | Voli: `2`
  4. `TPA` — `168.00 min` | Voli: `2`
  5. `JAX` — `170.00 min` | Voli: `1`
- **Parte 2 da `JFK`**:
  - `K = 3`, `T_max = 600.0` → **Totale voli: `9`** | **Durata: `495.00 min`**  
    `JFK (NY) -> PBI (FL)` (174.00 min, 3 voli) → `PBI (FL) -> LGA (NY)` (161.50 min, 2 voli) → `LGA (NY) -> FLL (FL)` (159.50 min, 4 voli)
  - `K = 4`, `T_max = 850.0` → **Totale voli: `10`** | **Durata: `681.00 min`**  
    `JFK (NY) -> PBI (FL) -> LGA (NY) -> FLL (FL) -> AUS (TX)` (`FLL -> AUS`: 186.00 min, 1 volo)
  - `K = 3`, `T_max = 300.0` → **Nessun tour ammissibile** (verificare gestione pulita + reset di `best_voli`).

### Test 2 — `Delta Air Lines Inc.` (`DL`), `D_min = 600`
- **Grafo**: `79` nodi, `235` archi.
- **Top 5 hub (`out_degree`)**: `ATL` (`39`), `MSP` (`24`), `DTW` (`16`), `LAX` (`14`), `SLC` (`12`).
- **Raggiungibili da `ATL`**: `67` aeroporti raggiungibili, `39` diretti.
- **Parte 2 da `ATL`, `K = 4`, `T_max = 700.0`**:
  - **Totale voli: `18`** | **Durata: `618.48 min`**  
    `ATL (GA) -> LGA (NY)` (130.14 min, 7) → `LGA (NY) -> MSP (MN)` (177.67 min, 3) → `MSP (MN) -> SEA (WA)` (206.00 min, 5) → `SEA (WA) -> SLC (UT)` (104.67 min, 3)
