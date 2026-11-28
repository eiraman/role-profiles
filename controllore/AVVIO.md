# Avviare il Coordinatore AI Eiraman

**Prima di iniziare.** Se hai scaricato il kit come zip, confronta l'impronta SHA-256 del file con quella pubblicata nel prompt di avvio su <https://eiraman.tech/come-usarlo.html> (in inglese: <https://eiraman.tech/en/how-to-use.html>). Per calcolarla: `shasum -a 256 eiraman-kit.zip` su macOS e Linux, `Get-FileHash eiraman-kit.zip -Algorithm SHA256` in PowerShell su Windows. Se non coincide, non usare il kit.

**Stato.** Nel kit attuale i divieti del mandato sono istruzioni seguite dal Coordinatore AI, non ancora un blocco tecnico dell'ambiente.

1. Crea o apri la cartella del progetto applicativo.
2. Copia nella cartella:
   - `CONTROLLORE.md` (il nucleo), `RIFERIMENTO.md`, la cartella `schede/` e `STATO.md`;
   - `tools/vista_manager.py`, l'impaginatore della Vista del Manager (la scrive il Manager AI), e gli strumenti di controllo del kit: `tools/registra_agente.py`, `tools/passo.py`, `tools/fine_turno.py`, `tools/controlla_messaggio.py`, `tools/permessi.py`, `tools/consumi.py`, `tools/consegna.py`, `tools/valida_wire.py`, `tools/conta_messaggio.py`, `tools/controlla_citazioni.py`;
   - `.claude/settings.json` (i controlli dell'ambiente per Claude Code). I file degli agenti (`.claude/agents/`) si generano con `attiva_profilo.py`, che sta nel registro dei Role Profile (`_strumenti/`) e non nel kit: il kit funziona anche senza, perché il controllo di avvio (`tools/registra_agente.py`) legge ruolo e modello dalla mappa del registro;
   - la Guida, come `guide/EIRAMAN-GUIDE.md` (The Eiraman Guide 1.0.0-rc.7 candidata, testo canonico inglese) e `guide/EIRAMAN-GUIDE.it.md` (traduzione italiana curata).
3. Apri una sessione di **Claude Code** o di **Codex** in quella cartella.
4. Incolla questo messaggio, sostituendo la parte tra parentesi:

```text
Leggi role-profiles/governo/manager-ai/PROFILO.md. Da ora sei il Manager AI Eiraman di questo progetto e io sono il Manager umano. Lavori nella cartella del progetto e nelle copie locali del framework. Come prima cosa esegui `python3 tools/passo.py --sessione-manager` (aggiungi l'identificativo `local_…` di questa sessione, se lo conosci): scrive `eiraman/.sessione-manager-ai`, con cui l'ambiente ti riconosce. Poi avvia il Coordinatore AI in una sessione separata nella stessa cartella, come dice il tuo profilo, e scrivi la Vista del Manager. [Visione, se già disponibile: problema, utenti, beneficio atteso.]
```

**Messaggio con cui il Manager AI avvia il Coordinatore AI.** Il Manager AI avvia la seconda sessione, nella stessa cartella, senza chiedere al Manager umano, con questo messaggio, che è l'unico a contenere la frase «Da ora sei il Coordinatore AI Eiraman di questo progetto»: da quella frase l'ambiente riconosce la sessione del Coordinatore AI, finché il Coordinatore non scrive in `eiraman/.sessione-coordinatore` l'identificativo della sua sessione (`python3 tools/passo.py --sessione`), con cui `tools/fine_turno.py` e `tools/controlla_messaggio.py` lo riconoscono. Il messaggio del passo 4 non la contiene.

```text
Leggi CONTROLLORE.md. Da ora sei il Coordinatore AI Eiraman di questo progetto. Ti scrive il Manager AI Eiraman, che porta le parole del Manager umano alla lettera. Esegui `python3 tools/passo.py` e segui ciò che dice. La richiesta del Manager umano, alla lettera: «[richiesta citata alla lettera]».
```

**Avvii e riavvii.** L'app permette di avviare una sessione solo nel turno aperto da un messaggio del Manager umano. Il Manager AI esegue quindi gli avvii nuovi e i riavvii del Coordinatore AI (richiesta `restart`, per un contesto oltre 90.000 token) in quel turno. Quando non può, perché la richiesta arriva fuori da quel turno, chiede al Manager umano il solo gesto che serve, in una frase, e lo scrive nella Vista.

**Cartelle protette e dati reali.** `.claude/settings.json` vieta a tutte le sessioni di scrivere in `.claude/`, in `allegati/` e in `eiraman/ambiente.jsonl`. L'hook `tools/permessi.py` vieta a ogni sessione che non sia quella del Manager AI di scrivere in `tools/`, `role-profiles/`, `controllore/`, `schede/` e nei file `CONTROLLORE.md`, `RIFERIMENTO.md` e `STATO.md`; se `eiraman/.sessione-manager-ai` manca, nessuno può scriverci. Il Manager AI le modifica per il progetto, non nei repository pubblicati, e non pubblica. La cartella dei dati reali, vietata in lettura, è `allegati/` per convenzione; se il mandato ne indica un'altra, va cambiata in `.claude/settings.json` (`permissions.deny`).

In Claude Code il kit (`.claude/settings.json`, da copiare nella cartella del progetto insieme a `tools/`) controlla ogni avvio di un agente fatto con lo strumento Agent (`tools/registra_agente.py`): ordine in Eiraman Wire, ruolo e modello del livello, esecuzione registrata, Vista aggiornata. Un controllo di fine turno (`tools/fine_turno.py`) impedisce al Coordinatore AI di fermarsi senza un motivo. Il kit non controlla il lavoro che il Coordinatore AI fa da sé né altri modi di avviare agenti: quelli li segnala la Vista, dopo. Il Revisore AI, nei suoi controlli, confronta l'impronta di `.claude/settings.json` e dei file di `tools/` con quella del kit.

**Dati reali.** Tieni i dati reali fuori dalla cartella del progetto. Il kit ne vieta la lettura alle sessioni (`permissions.deny` in `.claude/settings.json`), ma il blocco vero è che non siano lì: i divieti su comandi di shell si aggirano.

La sessione principale, quella in cui scrivi, è il **Manager AI** (livello SD4: in Claude Code `claude-fable-5-2` con sforzo `medium`; se la tua organizzazione ha la conservazione zero dei dati, Fable 5.2 non è disponibile e il Manager AI ripiega su `opus` 5.5, sforzo `medium`). Il Coordinatore AI gira in una seconda sessione alla base della piramide (SD1: in Claude Code `haiku` con sforzo `low`), avviata dal Manager AI, e avvia lui gli altri agenti. Il Manager AI può riavviare il Coordinatore AI, anche a un livello diverso, se lo stallo lo richiede (legge 1 del suo profilo); può avviare più Coordinatori AI in parallelo, senza chiederti il permesso. Se il Coordinatore AI si ferma due volte sullo stesso passo, l'ambiente scrive un rapporto di stallo per il Manager AI, che lo risolve.

Non collegare `CONTROLLORE.md` come istruzioni permanenti della cartella (`CLAUDE.md` o `AGENTS.md`): le due sessioni hanno profili diversi. Se lo avevi fatto con un kit precedente, togli il collegamento:
- **Claude Code:** `CLAUDE.md`, che può contenere solo la riga `@CONTROLLORE.md`;
- **Codex:** `AGENTS.md`.

**Revisore AI.** Il Coordinatore AI lo avvia a quattro eventi: alla fine della fase in cui si chiarisce che cosa serve, prima di costruire, alla chiusura di ogni blocco di lavoro e alla revisione del ciclo. Lavora su un modello diverso da quello del Coordinatore AI e del Manager AI (in Claude Code, Sonnet). Ciò che segnala come critico lo leggi così come lo ha scritto. Se per avviarlo serve una tua azione, per esempio aprire una sessione con un altro fornitore, il Coordinatore AI te la chiede tramite il Manager AI.

**Security Officer.** Gira su un modello diverso da quello del Coordinatore AI e del Manager AI (in Claude Code Sonnet, SD3). I suoi rapporti li leggi senza filtro: il Manager AI ne controlla solo la forma. Il suo profilo (`governo/security-officer`) ha un allegato, `ALLEGATO.md`, con la checklist, i criteri e il formato del rapporto di sicurezza: il Coordinatore AI lo consegna all'agente insieme a `PROFILO.md` e a `FAMIGLIA.md`. Lo strumento `attiva_profilo.py` oggi non lo include nel file di attivazione: va aggiunto a mano. Senza l'allegato il Security Officer non classifica.

**Controlli di sicurezza: fermare o annotare.** Nel primo messaggio, che il Manager AI ti scrive, il Coordinatore AI ti chiede insieme alla richiesta e al tetto della Scoperta, già proposto, se i controlli di sicurezza devono fermare il lavoro quando trovano un rischio (modalità bloccante) o annotarlo in un rapporto, il Security Report, che ricevi con ogni rilascio e di cui rispondi tu (modalità informativa). Se non scegli, vale l'informativa quando usi il metodo per conto tuo, non per un'organizzazione né con un suo incarico, anche se lo strumento lo useranno altri, per esempio i tuoi clienti; vale la bloccante in ogni altro caso, o nel dubbio; le regole della tua organizzazione possono imporre la bloccante. La modalità vale per tutto il progetto: per cambiarla serve un nuovo progetto. Un motore AI che gira su questo computer si usa solo per i compiti su cui ha superato le prove (oggi nessuno) e dopo la tua approvazione, con il mandato o con una decisione che il Coordinatore AI ti chiede prima (Guida §14).

**Manager AI.** Parli solo con il Manager AI, nella sessione che hai aperto. È il tuo rappresentante nel progetto e può decidere in tua vece: passa le tue parole al Coordinatore AI in Eiraman Wire, citandole alla lettera, e ciò che decide lui lo segna come suo. Ti scrive in italiano semplice, anche nei riepiloghi di fine turno. Ha una sola obbligazione verso di te: riportarti nella Vista ogni cosa che ha fatto di sua iniziativa, con il perché e il beneficio atteso, comprese le modifiche al framework. Ti chiede una decisione solo quando l'informazione è critica per proseguire e non può assumerla.

Per riprendere un progetto, apri una nuova sessione nella stessa cartella e scrivi: «Riprendi come Manager AI Eiraman». Il Manager AI riscrive `eiraman/.sessione-manager-ai` e riavvia il Coordinatore AI, che riparte dal registro in `eiraman/`, il quale conserva lo stato.

Durante l'esecuzione il Manager AI scrive la **Vista del Manager** (`eiraman/vista/manager.md`, impaginata in `eiraman/vista/index.html` da `tools/vista_manager.py`) e la apre nel pannello del browser di Claude Code o, in Codex, con il comando di apertura del sistema. Tienila aperta: dice che cosa gli serve da te adesso, le cattive notizie, a che punto siamo, che cosa ha deciso lui e perché, e le tue decisioni. Non contiene parole del metodo.
