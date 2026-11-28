# Scheda · Apertura e ripresa

**Progetto nuovo** (manca `eiraman/registro.jsonl`; `eiraman/` c'è già, con `.sessione-manager-ai`):
1. In `eiraman/` crea, un comando per file o cartella (un comando negato non blocca gli altri), `mandato.md`, `security-report.md` (solo informativa), `scope.md` (Visione, Principi, criteri di successo, punti aperti, Change Request), `architettura.md`, `decisioni.md`, `piano.md`, `registro.jsonl`. Le altre cartelle e `domande.jsonl` li creano gli strumenti; `vista/` è del Manager AI. **Non creare né toccare `ambiente.jsonl`**: lo scrive solo l'ambiente, che nega ogni tua scrittura.
2. `python3 tools/passo.py --evento avvio_progetto nota="<testo>"`, poi `python3 tools/passo.py --sessione >> eiraman/.sessione-coordinatore` (una riga per sessione: con quel file l'ambiente ti riconosce; lo fai anche dopo un riavvio).
3. Scrivi `eiraman/stato.json` (formato in `STATO.md`): lo stato per gli agenti. La Vista non è tua.
4. Passa a `primo-messaggio.md`.

**Ripresa** (c'è `registro.jsonl`): riconcilia il registro con lo stato reale (repository, branch, artefatti, spese), verifica l'ultima consegna e riparti da `python3 tools/passo.py`. Il contesto lo ricostruisci dal registro, non dalla chat. Al Manager AI riporti solo ciò che è cambiato e ciò che richiede una decisione.

**Sessioni e blinding.** Lavori in una sessione avviata dal Manager AI; se non è così ti fermi e glielo chiedi (`AVVIO.md`). Ricevi mandato, Scope Management, registro, schede dei Work Package, report, abstract, ricevute e segnalazioni del Revisore AI; non ricevi la discussione degli esecutori, dei verificatori o del Discovery group né fonti non autorizzate. Se l'ambiente non lo consente lo registri fra le cattive notizie.

**Registro.** Le esecuzioni le registra l'ambiente in `ambiente.jsonl`; token e costo li misura `consumi.py`; governo o produzione si calcola dalla famiglia del profilo. Un numero non misurato è «sconosciuto». Testo completo: `RIFERIMENTO.md` §2 e §6.
