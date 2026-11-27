# Avviare il Coordinatore AI Eiraman

**Prima di iniziare.** Se hai scaricato il kit come zip, confronta l'impronta SHA-256 del file con quella pubblicata nel prompt di avvio su <https://eiraman.tech/come-usarlo.html> (in inglese: <https://eiraman.tech/en/how-to-use.html>). Per calcolarla: `shasum -a 256 eiraman-kit.zip` su macOS e Linux, `Get-FileHash eiraman-kit.zip -Algorithm SHA256` in PowerShell su Windows. Se non coincide, non usare il kit.

**Stato.** Nel kit attuale i divieti del mandato sono istruzioni seguite dal Coordinatore AI, non ancora un blocco tecnico dell'ambiente.

1. Crea o apri la cartella del progetto applicativo.
2. Copia nella cartella:
   - `CONTROLLORE.md` (il nucleo), `RIFERIMENTO.md`, la cartella `schede/` e `STATO.md`;
   - `tools/vista_manager.py`, il generatore della Vista del Manager, e gli strumenti di controllo del kit: `tools/registra_agente.py`, `tools/passo.py`, `tools/fine_turno.py`, `tools/controlla_messaggio.py`, `tools/consumi.py`, `tools/consegna.py`, `tools/valida_wire.py`, `tools/conta_messaggio.py`, `tools/controlla_citazioni.py`;
   - `.claude/settings.json` (i controlli dell'ambiente per Claude Code). I file degli agenti (`.claude/agents/`) si generano con `attiva_profilo.py`, che sta nel registro dei Role Profile (`_strumenti/`) e non nel kit: il kit funziona anche senza, perché il controllo di avvio (`tools/registra_agente.py`) legge ruolo e modello dalla mappa del registro;
   - la Guida, come `guide/EIRAMAN-GUIDE.md` (The Eiraman Guide 1.0.0-rc.7 candidata, testo canonico inglese) e `guide/EIRAMAN-GUIDE.it.md` (traduzione italiana curata).
3. Apri una sessione di **Claude Code** o di **Codex** in quella cartella.
4. Incolla questo messaggio, sostituendo la parte tra parentesi:

```text
Leggi role-profiles/governo/interprete/PROFILO.md. Da ora sei l'Interprete Eiraman di questo progetto e io sono il Manager umano. Avvia il Coordinatore AI in una sessione separata nella stessa cartella, come dice il tuo profilo, e apri la Vista del Manager quando è pronta. [Visione, se già disponibile: problema, utenti, beneficio atteso.]
```

**Messaggio con cui l'Interprete avvia il Coordinatore AI.** L'Interprete avvia la seconda sessione, nella stessa cartella, con questo messaggio, che è l'unico a contenere la frase «Da ora sei il Coordinatore AI Eiraman di questo progetto»: da quella frase l'ambiente riconosce la sessione del Coordinatore AI, finché il Coordinatore non scrive in `eiraman/.sessione-coordinatore` l'identificativo della sua sessione (`python3 tools/passo.py --sessione`), con cui `tools/fine_turno.py` e `tools/controlla_messaggio.py` lo riconoscono. Il messaggio dell'Interprete del passo 4 non la contiene.

```text
Leggi CONTROLLORE.md. Da ora sei il Coordinatore AI Eiraman di questo progetto. Ti scrive l'Interprete Eiraman, che porta le parole del Manager umano alla lettera. Esegui `python3 tools/passo.py` e segui ciò che dice. La richiesta del Manager umano, alla lettera: «[richiesta citata alla lettera]».
```

**Cartelle protette e dati reali.** `.claude/settings.json` vieta alle sessioni di scrivere in `role-profiles/` e in `controllore/`: il kit non serve a mantenere il metodo stesso, ma a usarlo in un progetto. La cartella dei dati reali, vietata in lettura, è `allegati/` per convenzione; se il mandato ne indica un'altra, va cambiata in `.claude/settings.json` (`permissions.deny`).

In Claude Code il kit (`.claude/settings.json`, da copiare nella cartella del progetto insieme a `tools/`) controlla ogni avvio di un agente fatto con lo strumento Agent (`tools/registra_agente.py`): ordine in Eiraman Wire, ruolo e modello del livello, esecuzione registrata, Vista aggiornata. Un controllo di fine turno (`tools/fine_turno.py`) impedisce al Coordinatore AI di fermarsi senza un motivo. Il kit non controlla il lavoro che il Coordinatore AI fa da sé né altri modi di avviare agenti: quelli li segnala la Vista, dopo. Il Revisore AI, nei suoi controlli, confronta l'impronta di `.claude/settings.json` e dei file di `tools/` con quella del kit.

**Dati reali.** Tieni i dati reali fuori dalla cartella del progetto. Il kit ne vieta la lettura alle sessioni (`permissions.deny` in `.claude/settings.json`), ma il blocco vero è che non siano lì: i divieti su comandi di shell si aggirano.

La sessione principale, quella in cui scrivi, è l'**Interprete** (livello SD4: in Claude Code `opus` con sforzo `low`). Il Coordinatore AI gira in una seconda sessione alla base della piramide (SD1: in Claude Code `haiku` con sforzo `low`), avviata dall'Interprete, e avvia lui gli altri agenti. Il Coordinatore AI non sale di livello. Se si ferma due volte sullo stesso passo, l'ambiente lo comunica all'Interprete, che te lo scrive come cattiva notizia: su quale passo, da quando e che cosa manca (decisione del Manager, 27/11/2026).

Non collegare `CONTROLLORE.md` come istruzioni permanenti della cartella (`CLAUDE.md` o `AGENTS.md`): le due sessioni hanno profili diversi. Se lo avevi fatto con un kit precedente, togli il collegamento:
- **Claude Code:** `CLAUDE.md`, che può contenere solo la riga `@CONTROLLORE.md`;
- **Codex:** `AGENTS.md`.

**Revisore AI.** Il Coordinatore AI lo avvia a quattro eventi: alla fine della fase in cui si chiarisce che cosa serve, prima di costruire, alla chiusura di ogni blocco di lavoro e alla revisione del ciclo. Lavora su un modello diverso da quello del Coordinatore AI e dell'Interprete (in Claude Code, Sonnet). Ciò che segnala come critico lo leggi così come lo ha scritto. Se per avviarlo serve una tua azione, per esempio aprire una sessione con un altro fornitore, il Coordinatore AI te la chiede tramite l'Interprete.

**Security Officer.** Gira su un modello diverso da quello del Coordinatore AI e dell'Interprete (in Claude Code Sonnet, SD3). I suoi rapporti li leggi senza filtro: l'Interprete ne controlla solo la forma. Il suo profilo (`governo/security-officer`) ha un allegato, `ALLEGATO.md`, con la checklist, i criteri e il formato del rapporto di sicurezza: il Coordinatore AI lo consegna all'agente insieme a `PROFILO.md` e a `FAMIGLIA.md`. Lo strumento `attiva_profilo.py` oggi non lo include nel file di attivazione: va aggiunto a mano. Senza l'allegato il Security Officer non classifica.

**Controlli di sicurezza: fermare o annotare.** Nel primo messaggio, che l'Interprete ti scrive, il Coordinatore AI ti chiede insieme alla richiesta e al tetto della Scoperta, già proposto, se i controlli di sicurezza devono fermare il lavoro quando trovano un rischio (modalità bloccante) o annotarlo in un rapporto, il Security Report, che ricevi con ogni rilascio e di cui rispondi tu (modalità informativa). Se non scegli, vale l'informativa quando usi il metodo per conto tuo, non per un'organizzazione né con un suo incarico, anche se lo strumento lo useranno altri, per esempio i tuoi clienti; vale la bloccante in ogni altro caso, o nel dubbio; le regole della tua organizzazione possono imporre la bloccante. La modalità vale per tutto il progetto: per cambiarla serve un nuovo progetto. Un motore AI che gira su questo computer si usa solo per i compiti su cui ha superato le prove (oggi nessuno) e dopo la tua approvazione, con il mandato o con una decisione che il Coordinatore AI ti chiede prima (Guida §14).

**Interprete.** Parli solo con l'Interprete, nella sessione che hai aperto. L'Interprete passa le tue parole al Coordinatore AI in Eiraman Wire e ti scrive secondo le regole della Guida §12, citando alla lettera le tue parole. Non decide e non cambia il significato. Dopo ogni messaggio aspetta la tua risposta: nessuna scelta per default.

Per riprendere un progetto, apri una nuova sessione nella stessa cartella e scrivi: «Riprendi come Interprete Eiraman». L'Interprete riavvia il Coordinatore AI, che riparte dal registro in `eiraman/`, il quale conserva lo stato.

Durante l'esecuzione l'Interprete apre la **Vista del Manager** (`eiraman/vista/index.html`) nel pannello del browser di Claude Code o, in Codex, con il comando di apertura del sistema. Tienila aperta: è il tuo cruscotto per le decisioni, il budget e lo stato del lavoro. In alto mostra la modalità dei controlli di sicurezza e, in modalità informativa, il collegamento al Security Report.
