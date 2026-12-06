# Formato di `eiraman/stato.json` (stato per gli agenti)

Il Coordinatore AI mantiene `eiraman/stato.json`: lo **stato per gli agenti** (CR-035). Non genera più una pagina per la persona: la Vista del Manager la scrive il Manager AI e la impagina `tools/vista_manager.py`. Il Manager AI legge questo file e, di norma, nient'altro (legge 3 del suo profilo). I file narrativi (`mandato.md`, `decisioni.md`, `piano.md`, `registro.jsonl`) restano la fonte di dettaglio.

Lo aggiorni all'apertura, a ogni Do nuovo o chiuso, al superamento di una soglia di budget, alla chiusura di una Wave, alla revisione del ciclo e, per i pacchetti in corso, almeno una volta al giorno di lavoro. Ogni dato numerico ha la sua fonte nel registro; non misurato è «sconosciuto», mai zero. `aggiornato` e ogni data li scrive `date -u`.

```json
{
  "progetto": "Nome del progetto",
  "visione": "Una frase: problema, utenti, beneficio",
  "metodo": "The Eiraman Guide 1.0.0-rc.8",
  "modalita": "bloccante | informativa",
  "classe": 0,
  "livello": 0,
  "fase": "Scoperta | POC | Design e planning | Scale | Accettazione ed esercizio",
  "aggiornato": "2026-11-25T10:00:00Z",
  "limiti": {"domande_per_messaggio": 5, "soglia_contesto": 150000, "ruoli_iterazione": 2},
  "ciclo": {"numero": 1, "inizio": "2026-11-24", "revisione": "AAAA-MM-GG",
            "quota_governo": {"governo": 3.2, "totale": 12.5},
            "fuori_catalogo": {"task": 2, "totale": 31}},
  "budget": {"valuta": "EUR", "tetto": 100, "speso": 12.5, "sconosciuto": 3, "nota": "3 esecuzioni senza importo"},
  "cattive_notizie": [{"testo": "Una prova è fallita ed è stata ripetuta.", "data": "2026-11-25T09:00:00Z"}],
  "decisioni": [{"id": "Do-04", "titolo": "Scelta dello stack", "domanda": "Quale opzione scegli?",
                 "opzioni": [{"nome": "A", "effetto": "costi, tempi, funzioni"}], "raccomandazione": "A, perché …",
                 "scadenza": "2026-11-27", "se_non_rispondi": "Il pacchetto resta sospeso.", "stato": "aperto | deciso | scaduto", "esito": ""}],
  "pacchetti": [{"id": "WP-W1-01", "titolo": "…", "wave": "W1", "fase": "Scoperta | POC | Design e planning | Scale | Accettazione ed esercizio",
                 "avanzamento": "completato | in corso | da fare", "controlli": {"superati": 4, "totale": 10},
                 "stima_costo": 18, "costo_effettivo": 20.5, "descrizione": "Che cosa produce",
                 "squad": [{"ruolo": "…", "profilo": "…", "modello": "nome esatto del modello"}],
                 "dipende": ["WP-W1-00"], "file": ["src/prenotazioni/"], "criteri": "eiraman/criteri/WP-W1-01.md", "area": "prenotazioni", "prova": false,
                 "tecnico": "aperto | chiuso su prova | sospeso", "accettazione": "da fare | accettato | rifiutato",
                 "pubblicazione": "no | sì", "evidenza": "percorso relativo"}],
  "consegne": ["Funzione X accettata con prova."],
  "prossimo_ciclo": "Che cosa propone il Coordinatore AI per il ciclo successivo.",
  "agenti": {"…": "scritta dall'ambiente, vedi sotto: non la scrivi"}
}
```

**Campi.** `modalita`: la modalità della classificazione registrata all'apertura; in informativa `classe` resta `null` e il Security Report corrente è `eiraman/security-report.md` (copia intera e immutata). `limiti.domande_per_messaggio`: tetto delle domande di un messaggio al Manager umano (default 5), che `consegna.py manager` fa rispettare. `limiti.ruoli_iterazione`: quanti membri, oltre al Facilitatore, lavorano in ogni iterazione della Scoperta e del Design (un numero o l'elenco degli id; senza valore lo proporziona `passo.py` alla dimensione del progetto: 2 per un progetto piccolo); lo cambia il Manager AI (CR-037). `limiti.giri_correzione`: giri di correzione per pacchetto prima di una scelta aperta per il Manager AI (dal mandato; default 2; CR-047, regola 7). Il campo «maximum correction rounds» della scheda del Work Package (Guida §9) è `limiti.giri_correzione` più i giri che il Manager AI concede al pacchetto (`decisione_manager_ai … giri=<n>`). `pacchetti[].dipende`: gli id dei pacchetti da cui dipende, `[]` per «nessuna»; si scrive con `passo.py --pacchetto … dipende=<id,id…|nessuna>` e senza il campo il pacchetto non è pronto (regola 2). `pacchetti[].criteri`: il file dei criteri di revisione fissato prima della costruzione (regola 6). `pacchetti[].area`: l'area dell'insieme di regressione (default: l'id del pacchetto; regola 7). `pacchetti[].prova`: `true` per una prova di costruzione, che parte solo con la prova di isolamento registrata e superata in `eiraman/evidenze/<pacchetto>-isolamento.md` (regola 8). Eventi di registro: `criteri_fissati` e `rifiuto_revisione` (`RIFERIMENTO.md`, riquadro CR-047). `limiti.soglia_contesto`: token oltre i quali `passo.py` chiede il riavvio del Coordinatore (default 150.000, valore indicativo): lo cambia il Manager AI. `pacchetti[].fase` e `avanzamento`: un pacchetto avviato o completato di una fase successiva con una fase precedente non chiusa è un'anomalia che il Manager AI vede; senza `avanzamento` un pacchetto è «completato» se `tecnico` è «chiuso su prova», altrimenti «da fare». `controlli` vale solo per i pacchetti in corso (controlli obbligatori superati sul totale, regola del denominatore, Guida §12). Un pacchetto con `"tipo": "coordinamento"` è lavoro tuo, senza agente esecutore. `ciclo.quota_governo` e `ciclo.fuori_catalogo` (Guida §8, «Governance cycle»; §7.1, «Fallback»): numeratore e denominatore, «sconosciuta» se mancano. Facoltativi: `rischi`, `escalation_ciclo`, `indicatore_do`. `documenti`: elenco `{titolo, percorso, livello}` dei documenti di progetto che `vista_manager.py` pubblica in `documenti.html`; se manca, l'elenco di default (mandato, `profilo-di-rischio.md` originale e immutato in bloccante, `security-report.md` in informativa, architettura, piano, decisioni, rischi, revisioni del ciclo). `pacchetti[].file` (CR-054): i file che il pacchetto scrive (percorsi, cartelle o schemi), `[]` se dichiara `nessuno`; lo scrive `passo.py --pacchetto … file=…`, obbligatorio per un pacchetto di costruzione nuovo. Un pacchetto aperto prima, senza il campo, resta valido: la sovrapposizione con gli altri non si controlla.

**La chiave `agenti`** la scrive l'ambiente a ogni fine turno (`tools/fine_turno.py`, non tu) e il Manager AI la legge: `passo` (passo corrente, esito, che cosa manca), `ultimo_passo` (l'ultima risposta di `passo.py`), `stalli`, `pacchetti` (per ognuno il file di uscita di ogni esecuzione e se esiste), `domande_aperte` (con il messaggio che le porta), `domande_rinviate` (respinte dal Manager, da riproporre), `avvii_respinti` (dall'hook, con il motivo), `in_corso`, `spesa` (tetto, speso, frazione, `per_agente`, contesto attuale del Coordinatore e soglia), `contesto` (per ogni sessione: agente, modello, turni e dimensione del contesto all'ultimo turno, misurati da `consumi.py`: il Manager AI li usa per stimare se riavviare), `avvisi_pacchetti` (pacchetti con una fase non riconosciuta, o a cui manca `dipende`, i criteri di revisione o un abstract valido di una fase già superata: ogni avviso dice che cosa aggiungere), `rifiuti_revisione` (per pacchetto i rifiuti della revisione e il limite di giri), `avvisi_backlog` (backlog del Design senza la sezione «Amministrazione e dati» o senza criteri di accettazione), `deroghe` (le deroghe del Manager AI: id, tipo, legge, motivo, `in_vigore`, e per un rinvio a data il campo `ripresa` quando la data è passata), `stime` (le stime registrate: tetto della Scoperta, scelte aperte), `scelte_aperte` (le scelte riservate che il Coordinatore ha registrato con `passo.py --scelta`, con testo, alternative e il loro effetto, stima, pacchetto sospeso, spesa misurata al momento e, per i punti `criteri` e `giri_correzione`, `decisione`: la sintassi con cui il Manager AI la chiude, CR-047) e `scelte_decise` (le ultime decisioni del Manager AI). Il Coordinatore non chiede approvazioni e non rivede i costi: registra spesa misurata, stime e scelte aperte, e il Manager AI decide (CR-036, D26). Se riscrivi `stato.json`, lascia la chiave com'è.
