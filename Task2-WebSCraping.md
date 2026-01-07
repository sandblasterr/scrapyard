Introduzione – Perché il web scraping
Circa due anni fa ho iniziato a utilizzare l’AI per generare codice in modo sistematico. Tra tutte
le possibilità offerte dall’automazione, il web scraping si è rivelato uno dei punti di ingresso
più accessibili e, allo stesso tempo, più potenti per creare valore concreto e monetizzabile.
Nel contesto attuale, web scraping significa acquisire informazioni dal web in modo
programmatico. In pratica, scriviamo software in grado di visitare siti internet, estrarre dati
rilevanti e organizzarli in strutture utilizzabili: tabelle, database, file Excel, CSV, JSON, ecc.
La differenza rispetto alla semplice navigazione manuale è la scala. Chiunque può copiare a
mano qualche informazione da un sito; il web scraping diventa davvero utile quando
dobbiamo gestire centinaia, migliaia o milioni di record, mantenendo ordine, coerenza e
aggiornabilità.
Dove sta il vero valore
Il valore del web scraping non è “rubare dati”, ma trasformare informazioni pubbliche e
frammentate in dataset strutturati e utilizzabili.
Uno dei miei primi lavori concreti è stato l’acquisizione di grandi quantità di informazioni
aziendali provenienti da siti web, cataloghi online e directory.
see
I dati raccolti includevano, ad esempio:
• nome dell’azienda
• indirizzo
• località
• settore
• contatti disponibili (telefono, email, sito web)
Tutto questo è stato organizzato in una tabella pulita e coerente, destinata a essere utilizzata
come lista di potenziali lead per attività di marketing e contatto commerciale.
Questo schema è estremamente ricorrente nel web scraping:
automazione → raccolta massiva → normalizzazione → utilizzo strategico dei dati
Quando colleghi un programma automatico a una fonte che contiene migliaia di aziende, stai
di fatto costruendo un sistema di acquisizione di potenziali clienti.
Il lato complesso: perché non è banale
Il web scraping è un campo apparentemente semplice, ma in realtà pieno di ostacoli tecnici.
Le informazioni più interessanti non sono quasi mai esposte in modo diretto:
• sono caricate dinamicamente via JavaScript
• sono visibili solo tramite browser
• sono protette da controlli anti-bot
• richiedono interazioni (scroll, click, filtri, paginazione)
Per questo motivo, nella pratica reale, il web scraping non è solo fare richieste HTTP.
Si utilizzano spesso strumenti di browser automation, come:
• Selenium
• Puppeteer
• Playwright
Questi strumenti permettono di controllare un vero browser via codice, simulando il
comportamento umano: aprire pagine, cliccare elementi, scorrere, attendere caricamenti,
compilare form.
Questa è solo la base. Man mano che si va avanti, entrano in gioco concetti più avanzati:
• gestione degli header HTTP
• controlli JavaScript lato client
• fingerprint del browser
• timing e comportamento “umano”
• gestione degli errori e dei blocchi
È importante capire una cosa fondamentale:
quasi tutte le protezioni possono essere aggirate, ma non con soluzioni magiche. Serve
osservazione, metodo e pazienza.
Approccio mentale corretto
Il web scraping non è “scrivere uno script e basta”.
È un processo iterativo fatto di:
• osservazione del sito
• test manuali
• tentativi automatici
• adattamento continuo
Ogni sito è un caso a sé. Non esiste uno scraper universale.
Il tuo compito specifico
Il tuo obiettivo sarà acquisire grandi quantità di informazioni aziendali nelle aree di Ticino e
Moesa.
1. Ricerca delle fonti
Il primo passo non è il codice, ma la mappa delle fonti.
Devi individuare dove queste informazioni sono pubblicamente accessibili, ad esempio:
• Google Maps
• motori di ricerca
• elenchi telefonici online
• registri di aziende
• marketplace locali
• portali di categoria
• siti istituzionali o associazioni
Crea una lista ragionata delle fonti, valutando:
• quantità di dati disponibili
• qualità delle informazioni
• facilità di accesso
• struttura delle pagine
2. Analisi manuale
Prima di automatizzare:
• naviga i siti a mano
• osserva come sono organizzati i dati
• verifica se c’è paginazione
• guarda cosa succede quando scorri o clicchi
Apri sempre gli strumenti di sviluppo del browser e cerca di capire:
• se i dati arrivano via richieste di rete
• se sono caricati dinamicamente
• se cambiano in base alle interazioni
3. Prima automazione semplice
Solo a questo punto inizi con una automazione basilare:
• aprire il sito
• navigare una lista
• estrarre pochi campi
• salvare i dati in una struttura semplice
All’inizio l’obiettivo non è la perfezione, ma:
far funzionare l’intero flusso end-to-end
Anche se raccogli solo 10 aziende, va bene.
4. Strutturazione dei dati
I dati raccolti devono essere utilizzabili.
Impara fin da subito a:
• usare tabelle coerenti
• normalizzare indirizzi e nomi
• evitare duplicati
• salvare in formati standard (CSV, Excel, database)
Uno scraper che raccoglie dati disordinati è inutile.
Conclusione
Il web scraping è uno strumento potente perché trasforma il web in una fonte di dati
strutturati.
Non è magia, non è immediato, ma è estremamente efficace se affrontato con metodo.
Seguendo questi passi:
1. mappatura delle fonti
2. analisi manuale
3. automazione progressiva
4. organizzazione dei dati
puoi acquisire in poco tempo un livello di competenza molto alto, soprattutto se lavori su
dataset reali e di grandi dimensioni come quelli delle aziende in Ticino e Moesa.
Questo documento non è una guida teorica: è una traccia operativa. Il resto lo farai
sporcandoti le mani sul codice e sui problemi reali.
0) Stack e strumenti (standard)
Linguaggio
• Python (default)
• Golang solo in casi limite (performance/parallelismo estremo o binario standalone),
ma prima Python.
Tool
• Selenium
• WebDriver
o Chrome → chromedriver
o Firefox → geckodriver
• JSON per risultati iniziali / test veloci
• SQLite per raccolte grandi e strutturate
• Excel (quando serve consegna “business friendly”)
• DevTools del browser (Inspect + Network + Console)
• Proxy (chiedi a Prandi quando sei bloccato o devi scalare)
1) Setup ambiente di lavoro (obbligatorio)
Obiettivo: creare un ambiente ripetibile, stabile e debuggabile.
Checklist:
• Python installato e funzionante
• Selenium installato
• Driver installato e compatibile con il browser
• Script minimo che:
1. avvia un browser automatizzato
2. apre una pagina
3. legge un elemento
4. stampa un valore
Regola d’oro: se qui non è stabile, tutto il resto crolla.
2) Esercizio base: “example.com” (palestra)
Obiettivo: imparare a “mirare” gli elementi e gestire il flusso.
Task:
• Apri https://example.com
• Estrai il titolo (h1) via CSS selector
• Estrai un paragrafo (p) via CSS selector
• Stampa i valori
Motivo: impari subito le 2 competenze base:
• selettori CSS
• estrazione dati + output
3) Metodo di attacco: da manuale a automatico
Prima di scrivere codice per un sito vero:
A) Ricognizione manuale (DevTools)
• Inspect: identifica struttura HTML e selettori
• Network: controlla se i dati arrivano da API / XHR / fetch
• Console: verifica errori JS, redirect, blocchi, ecc.
B) Definisci “schema dati” (prima del codice)
Decidi quali campi vuoi salvare. Esempio:
• name
• address
• phone
• website
• category
• source_url
• scraped_at
Se non hai schema, raccogli roba random e poi butti via tutto.
C) POC (Proof of Concept)
Fai funzionare lo scraper su:
• 1 pagina
• 10 risultati
• solo i campi principali
Questo ti evita di perdere ore “scalando” qualcosa che non funziona.
4) Output: JSON → SQLite/Excel (progressione corretta)
JSON (solo test / debug)
• perfetto per vedere subito se stai estraendo bene
• salva pochi record di prova
• utile per confrontare rapidamente versioni dello scraper
SQLite (raccolte serie e grandi)
• salva record strutturati
• evita duplicati (unique su source_url o chiave composta)
• ti permette di riprendere scraping interrotto
• è “scalabile abbastanza” per tantissimi casi
Tip consigliato: usa una UI per SQLite per vedere i risultati senza scrivere query ogni volta.
Esempi tipici: DB Browser for SQLite, DBeaver, TablePlus (scegline uno).
Excel (deliverable)
• quando devi consegnare a persone non tecniche
• quando serve filtrare/ordinare facilmente
• spesso: esporti da SQLite → Excel a fine scraping
5) Robustezza: rendilo “industriale” (non fragile)
Quando il POC funziona, aggiungi questi “mattoni”:
A) Attese intelligenti
• mai usare solo sleep() a caso
• usa wait per elementi, caricamenti, pagine dinamiche
B) Error handling e retry
• se una pagina fallisce, non deve crollare tutto
• logga errori + salva URL falliti per retry
C) Anti-duplicati e ripartenza
• salva progressivamente (non tutto alla fine)
• evita doppioni a livello DB
D) Normalizzazione dati
• indirizzi coerenti
• telefono pulito
• stringhe trim + case standard
• campi mancanti gestiti senza crash
6) Scaling: blocchi, rate limit, proxy
Se inizi a essere bloccato:
• rallenta (rate limit)
• randomizza timing e comportamenti base
• usa proxy quando serve (qui chiedi a Prandi)
• segmenta il lavoro (batch per zone, per categoria, per pagine)
Nota pratica: scalare è l’ultima fase. Prima deve essere stabile.
7) Loop di lavoro consigliato (sempre uguale)
Per ogni nuova fonte:
1. Ricognizione (Inspect + Network)
2. Schema dati
3. POC su 1 pagina
4. JSON test
5. SQLite produzione
6. Export Excel finale
7. Retry/cleanup/error list
Ripeti. È così che accumuli esperienza “veloce”: stesso processo, siti diversi.