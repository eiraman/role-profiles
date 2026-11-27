# Avviare il Coordinatore AI Eiraman

**Prima di iniziare.** Se hai scaricato il kit come zip, confronta l'impronta SHA-256 del file con quella pubblicata nel prompt di avvio su <https://eiraman.tech/come-usarlo.html> (in inglese: <https://eiraman.tech/en/how-to-use.html>). Per calcolarla: `shasum -a 256 eiraman-kit.zip` su macOS e Linux, `Get-FileHash eiraman-kit.zip -Algorithm SHA256` in PowerShell su Windows. Se non coincide, non usare il kit.

**Stato.** Nel kit attuale i divieti del mandato sono istruzioni seguite dal Coordinatore AI, non ancora un blocco tecnico dell'ambiente.

1. Crea o apri la cartella del progetto applicativo.
2. Copia nella cartella:
   - `CONTROLLORE.md` e `STATO.md`;
   - `tools/vista_manager.py`, il generatore della Vista del Manager;
   - la Guida, come `guide/EIRAMAN-GUIDE.md` (The Eiraman Guide 1.0.0-rc.7 candidata, testo canonico inglese) e `guide/EIRAMAN-GUIDE.it.md` (traduzione italiana curata).
3. Apri una sessione di **Claude Code** o di **Codex** in quella cartella.
4. Incolla questo messaggio, sostituendo la parte tra parentesi:

```text
Leggi role-profiles/governo/interprete/PROFILO.md e guide/EIRAMAN-GUIDE.md. Da ora sei l'Interprete Eiraman di questo progetto e io sono il Manager umano. Avvia il Coordinatore AI in una sessione separata nella stessa cartella, come dice il tuo profilo, e apri la Vista del Manager. [Visione, se già disponibile: problema, utenti, beneficio atteso.]
```

Il kit contiene `.claude/settings.json`, che in Claude Code fa passare ogni avvio di un agente dal controllo dell'ambiente (`tools/registra_agente.py`): ordine di lavoro in Eiraman Wire, esecuzione registrata, Vista aggiornata. Copialo nella cartella del progetto insieme a `tools/`.

La sessione in cui scrivi è l'**Interprete** (livello SD4: in Claude Code `opus` con sforzo `low`). Il Coordinatore AI gira in una seconda sessione alla base della piramide (SD1: in Claude Code `haiku` con sforzo `low`), avviata dall'Interprete, e avvia lui gli altri agenti.

Non collegare `CONTROLLORE.md` come istruzioni permanenti della cartella (`CLAUDE.md` o `AGENTS.md`): le due sessioni hanno profili diversi. Se lo avevi fatto con un kit precedente, togli il collegamento:
- **Claude Code:** `CLAUDE.md`, che può contenere solo la riga `@CONTROLLORE.md`;
- **Codex:** `AGENTS.md`.

**Revisore AI.** Prima della prima Wave il Coordinatore AI prepara l'ambiente del Revisore AI (profilo `governo/revisore-ai`), che lavora in una sessione separata, con i soli file del suo ruolo e, su un modello diverso da quello del Coordinatore AI (con il Coordinatore su Haiku, Sonnet, SD3). Se per avviarlo serve una tua azione, per esempio aprire una sessione con un altro fornitore, il Coordinatore AI te la chiede.

**Security Officer.** Gira su un modello diverso da quello del Coordinatore AI (con il Coordinatore su Haiku, Sonnet, SD3). Il suo profilo (`governo/security-officer`) ha un allegato, `ALLEGATO.md`, con la checklist, i criteri e il formato del rapporto di sicurezza: il Coordinatore AI lo consegna all'agente insieme a `PROFILO.md` e a `FAMIGLIA.md`. Lo strumento `attiva_profilo.py` oggi non lo include nel file di attivazione: va aggiunto a mano. Senza l'allegato il Security Officer non classifica.

**Controlli di sicurezza: fermare o annotare.** Nel primo messaggio il Coordinatore AI ti chiede se i controlli di sicurezza devono fermare il lavoro quando trovano un rischio (modalità bloccante) o annotarlo in un rapporto, il Security Report, che ricevi con ogni rilascio e di cui rispondi tu (modalità informativa). Se non scegli, vale l'informativa quando usi il metodo per conto tuo, non per un'organizzazione né con un suo incarico, anche se lo strumento lo useranno altri, per esempio i tuoi clienti; vale la bloccante in ogni altro caso, o nel dubbio; le regole della tua organizzazione possono imporre la bloccante. La modalità vale per tutto il progetto: per cambiarla serve un nuovo progetto. Un motore AI che gira su questo computer si usa solo per i compiti su cui ha superato le prove (oggi nessuno) e dopo la tua approvazione, con il mandato o con una decisione che il Coordinatore AI ti chiede prima (Guida §14).

**Interprete.** Parli solo con l'Interprete, nella sessione che hai aperto. L'Interprete passa le tue parole al Coordinatore AI in Eiraman Wire e ti scrive secondo le regole della Guida §12, citando alla lettera le tue parole. Non decide e non cambia il significato. Dopo ogni messaggio aspetta la tua risposta: nessuna scelta per default.

Per riprendere un progetto, apri una nuova sessione nella stessa cartella e scrivi: «Riprendi come Coordinatore AI Eiraman». Il registro in `eiraman/` conserva lo stato.

Durante l'esecuzione il Coordinatore AI apre la **Vista del Manager** (`eiraman/vista/index.html`) nel pannello del browser di Claude Code o, in Codex, con il comando di apertura del sistema. Tienila aperta: è il tuo cruscotto per le decisioni, il budget e lo stato del lavoro. In alto mostra la modalità dei controlli di sicurezza e, in modalità informativa, il collegamento al Security Report.
