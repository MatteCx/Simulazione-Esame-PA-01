# Programmazione Avanzata — Simulazione d'Esame Ex-Novo #01

## Gestione Rete Aeroportuale e Ottimizzazione Rotte

**Durata consigliata**: 2 ore (120 minuti)  
**Database**: `flightdelays_reduced.sql` (schema `flightdelays_reduced`)  
**Nota di setup**: importare `flightdelays_reduced.sql` in MySQL/DBeaver e verificare credenziali e porta (`3306` in locale o `3309` in laboratorio) in `database/connector.cnf`.

---

## Descrizione del Database

Il database `flightdelays_reduced` contiene informazioni su compagnie aeree, aeroporti e voli:
- `airlines` (`ID`, `IATA_CODE`, `AIRLINE`)
- `airports` (`ID`, `IATA_CODE`, `AIRPORT`, `CITY`, `STATE`, `COUNTRY`, `LATITUDE`, `LONGITUDE`, `TIMEZONE_OFFSET`)
- `flights` (`ID`, `AIRLINE_ID`, `FLIGHT_NUMBER`, `TAIL_NUMBER`, `ORIGIN_AIRPORT_ID`, `DESTINATION_AIRPORT_ID`, `SCHEDULED_DEPARTURE_DATE`, `DEPARTURE_DELAY`, `ELAPSED_TIME`, `DISTANCE`, `ARRIVAL_DATE`, `ARRIVAL_DELAY`)

---

## Parte 1 (fino a 21 punti)

Si vuole realizzare un'applicazione Python (architettura MVC con interfaccia Flet già predisposta in `UI/view.py`) che consenta di analizzare la rete degli aeroporti serviti da più compagnie aeree.

### 1.1 Costruzione del Grafo (`Crea Grafo`)
1. L'utente inserisce due valori interi positivi:
   - **`Min Compagnie (X)`**: numero minimo di compagnie aeree distinte (`X >= 1`);
   - **`Min Voli per Tratta (V)`**: numero minimo di voli complessivi tra due aeroporti (`V >= 1`).
   - Se uno dei due valori è mancante, non intero o `< 1`, mostrare un messaggio di errore tramite `self._view.show_alert(...)` senza sollevare eccezioni.
2. Alla pressione di **`Crea Grafo`**, costruire un **grafo semplice, non orientato e pesato** (`nx.Graph`) così definito:
   - **Vertici**: tutti gli aeroporti (`Airport`) serviti da **almeno `X` compagnie aeree distinte**, considerando sia i voli in partenza (`ORIGIN_AIRPORT_ID`) sia quelli in arrivo (`DESTINATION_AIRPORT_ID`).
   - **Archi**: esiste un arco non orientato tra due aeroporti distinti `u` e `v` presenti nel grafo se il **numero totale di voli tra `u` e `v` in entrambe le direzioni (`u -> v` e `v -> u` sommati)** è **`>= V`**.
   - **Attributi dell'arco**:
     - `weight`: numero totale di voli tra `u` e `v` nei due sensi;
     - `avg_dist`: distanza media (`AVG(DISTANCE)`) dei voli tra `u` e `v` nei due sensi.
3. Stampare nella `ListView` (`txt_result`, opportunamente ripulita):
   - Numero di vertici del grafo;
   - Numero di archi del grafo;
   - Numero di **componenti connesse** del grafo.
4. Abilitare tutti i controlli successivi della UI (`ddStartAirport`, `ddEndAirport`, `btnAnalyze`, `txtMaxLegs`, `txtMaxDistance`, `btnSearchItinerary`) e popolare entrambi i menu a tendina con tutti gli aeroporti presenti nel grafo, ordinati alfabeticamente per `IATA_CODE`.
   - *Attenzione*: se l'utente clicca **`Crea Grafo`** più volte con parametri diversi, il grafo, le mappe interne e le opzioni dei dropdown devono essere completamente ripuliti (nessun dato residuo o opzione duplicata).

### 1.2 Analisi delle Connessioni e Cammino Minimo (`Analizza Connessioni`)
1. L'utente seleziona un **`Aeroporto Partenza`** (obbligatorio) e opzionalmente un **`Aeroporto Arrivo`** dai dropdown.
   - Se `Aeroporto Partenza` non è selezionato (`None`), mostrare un alert tramite `show_alert(...)`.
2. Alla pressione di **`Analizza Connessioni`**, pulire `txt_result` e visualizzare:
   - L'elenco di tutti gli **aeroporti adiacenti** ad `Aeroporto Partenza`, ordinati per **numero di voli (`weight`) decrescente** e, a parità di voli, per **`IATA_CODE` crescente**. Per ciascun vicino indicare `IATA_CODE - Nome (Stato)`, il numero di voli e la distanza media (2 decimali).
   - La **dimensione della componente connessa** a cui appartiene `Aeroporto Partenza`.
   - Se è stato selezionato anche `Aeroporto Arrivo` (diverso da `Aeroporto Partenza`):
     - Verificare se `Aeroporto Arrivo` è **raggiungibile** da `Aeroporto Partenza`.
     - Se raggiungibile, calcolare e stampare il **cammino minimo per distanza complessiva** (somma degli `avg_dist` lungo le tratte, es. tramite Dijkstra / NetworkX), elencando la sequenza di aeroporti e la distanza totale (in miglia, 2 decimali).
     - Se non raggiungibile, stampare un messaggio esplicito.

---

## Parte 2 (fino a 30 punti)

### 2.1 Ricerca Ricorsiva dell'Itinerario Ottimo (`Cerca Itinerario Ottimo`)
1. L'utente inserisce/seleziona:
   - **`Aeroporto Partenza`** e **`Aeroporto Arrivo`** dai dropdown (entrambi obbligatori e **diversi** tra loro);
   - **`Max Tratte (M)`**: intero compreso tra `2` e `6` inclusi (`2 <= M <= 6`);
   - **`Distanza Max (D_max)`**: numero reale positivo (`float > 0`, espresso in miglia).
   - Validare tutti gli input mostrando un alert chiaro in caso di errore.
2. Implementare un **algoritmo ricorsivo (backtracking)** che determini il **cammino semplice** (nessun aeroporto visitato più di una volta) da `Aeroporto Partenza` ad `Aeroporto Arrivo` che soddisfi **tutti** i seguenti vincoli:
   1. **Lunghezza limitata**: il cammino contiene **al massimo `M` tratte** (archi), con almeno 1 tratta.
   2. **Vincolo di distanza**: la somma delle distanze medie (`avg_dist`) delle tratte del cammino è **`<= D_max`**.
   3. **Stati tutti distinti**: tutti gli aeroporti attraversati dal cammino (**inclusi partenza e arrivo**) devono appartenere a **Stati (`STATE`) tutti distinti** tra loro.
   4. **Traffico non decrescente**: percorrendo il cammino da partenza ad arrivo, il peso `weight` (numero di voli) delle tratte deve essere **monotono non decrescente** ($w_1 \le w_2 \le \dots \le w_k$).
3. **Obiettivo di ottimizzazione**: tra tutti i cammini ammissibili, trovare quello che **massimizza il punteggio totale**, definito come la **somma dei voli (`weight`)** delle tratte percorse.
4. **Output in UI**:
   - Se esiste una soluzione ammissibile, stampare:
     - ogni tratta del cammino (`u -> v | Voli: ... | Distanza: ... mi`);
     - il numero totale di tratte, la distanza complessiva (2 decimali) e il punteggio totale (somma dei voli).
   - Se **non esiste alcun itinerario ammissibile** (es. partenza e arrivo nello stesso Stato, aeroporti non connessi, o `D_max` troppo restrittivo), stampare un messaggio chiaro senza alcun crash.
   - Eseguire la ricerca più volte di fila con parametri diversi deve sempre produrre risultati puliti e coerenti.

---

## Valori di Riferimento per Autoverifica (Checkpoint)

Usa questi risultati verificati sul database per controllare i tuoi **3 Checkpoint** (DBeaver → `test_model.py` → UI):

### Parte 1 (`X = 8`, `V = 8`)
- **Grafo**: `40` nodi, `116` archi, `5` componenti connesse (una da `36` nodi e `4` nodi isolati: `JAX`, `MCI`, `PIT`, `RSW`).
- **Analisi `BOS` (MA)** → `10` vicini diretti; primi 5 in ordine:
  1. `DCA` (VA) — Voli: `19` | Distanza media: `399.00 mi`
  2. `ORD` (IL) — Voli: `15` | Distanza media: `867.00 mi`
  3. `BWI` (MD) — Voli: `13` | Distanza media: `369.00 mi`
  4. `LGA` (NY) — Voli: `13` | Distanza media: `184.00 mi`
  5. `PHL` (PA) — Voli: `13` | Distanza media: `280.00 mi`
- **Cammino minimo per distanza `BOS` → `LAX`**: `BOS -> ORD -> LAX` (`2611.00 mi`).
- **Raggiungibilità `BOS` → `JAX`**: non raggiungibile (`JAX` è isolato).

### Parte 2 (su grafo `X = 8`, `V = 8`, partenza `BOS`, arrivo `LAX`)
1. **`M = 4`, `D_max = 3200.0`**:
   - Cammino ottimo (`4` tratte): `BOS (MA) -> ATL (GA) -> DEN (CO) -> LAS (NV) -> LAX (CA)`
   - Tratte: `11` (`946.00 mi`) → `13` (`1199.00 mi`) → `15` (`628.00 mi`) → `20` (`236.00 mi`)
   - **Punteggio totale**: `59` voli | **Distanza totale**: `3009.00 mi`
2. **`M = 5`, `D_max = 3500.0`**:
   - Cammino ottimo (`4` tratte): `BOS (MA) -> LGA (NY) -> ATL (GA) -> ORD (IL) -> LAX (CA)`
   - Tratte: `13` (`184.00 mi`) → `18` (`762.00 mi`) → `18` (`606.00 mi`) → `26` (`1744.00 mi`)
   - **Punteggio totale**: `75` voli | **Distanza totale**: `3296.00 mi`
3. **`M = 4`, `D_max = 2000.0`**:
   - **Nessun itinerario ammissibile** (verificare che la UI gestisca il caso pulitamente e che non restino i `75` voli della ricerca precedente!).
