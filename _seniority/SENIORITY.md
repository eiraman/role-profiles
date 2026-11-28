# Seniority Digitale

Versione 0.4.0 · 28 novembre 2026 · Metodo: The Eiraman Guide 1.0.0-rc.7 (candidata, §7 e §7.1; CR-033, RFC 0007) · Stato: **candidata locale, non pubblicata**

In un'organizzazione ogni persona lavora al livello che il compito richiede. Eiraman applica la stessa regola agli agenti. La **Seniority Digitale** di un agente è la combinazione di **motore** e **livello di ragionamento** (effort) con cui il Coordinatore AI lo attiva.

La squadra è una **piramide**. La base fa la maggior parte del lavoro, con motori piccoli e ragionamento basso. I livelli alti sono pochi e servono a rivedere, non a eseguire.

## 1. Mappa per livello

La fonte leggibile da strumenti è `seniority.json`.

| Livello | Nome | Claude Code | Codex | GitHub Copilot | Locale | Rivisto da |
|---|---|---|---|---|---|---|
| SD1 | Junior | `haiku`, `low` | `gpt-6-luna`, `low` | Claude Haiku 5.5 | Qwen3.6-35B-A3B; Gemma 4 26B-A4B (ragionamento off) | SD2 |
| SD2 | Professional | `haiku`, `high` | `gpt-6-luna`, `high` | Claude Haiku 5.5 | Qwen3.6-27B; Gemma 4 31B (ragionamento on), solo dopo il banco | SD3 |
| SD3 | Senior | `sonnet`, `medium` | `gpt-6.2-sol`, `medium` | Claude Sonnet 5.5 | nessuno | SD4 |
| SD4 | Lead | `opus`, `high` (Manager AI, configurazione dei piloti; Fable 5.2 `medium` alternativa da misurare) | `gpt-6.2-astra`, `low` | Claude Opus 5.5 | nessuno | Manager umano |
| SD5 | Principal | `opus`, `medium` | `gpt-6.2-astra`, `medium` | Claude Opus 5.5 | nessuno | Manager umano |

Note.
- In Copilot il file dell'agente sceglie il modello, non il ragionamento. Quindi SD1 e SD2 coincidono, come SD4 e SD5.
- Il motore locale è una **configurazione di SD1**, non un livello a parte. Per SD2 è ammesso solo dopo il banco. Regole e qualificazione: `MOTORE-LOCALE.md`.
- La corrispondenza è una **valutazione dei manutentori**, non l'esito di una prova (Guida §7.1, «Catalogue»). **Oggi nessuna configurazione è provata**: in `seniority.json` tutte portano `"provata": false`.
- SD5 solo dopo un Do con budget dichiarato. Tetto della mappa: opus medium. Fable, xhigh e max solo con un Do motivato; fa eccezione il Manager AI (SD4), che lavora su Opus a sforzo `high` senza un Do (CR-035; CR-041, D-041-C).

## 2. Assegnazione per ruolo

Il livello si assegna al **ruolo**, non al singolo task.

| Livello | Chi |
|---|---|
| SD1 | tutti i ruoli non elencati sotto, Coordinatore AI compreso: esecuzione, test, coordinamento su un ingresso delimitato ricevuto da un agente |
| SD2 | planning e design (analista funzionale, UX designer, architetti); verificatori del lavoro SD1 (tester, revisore di test e qualità, specialista di accessibilità) |
| SD3 | Business Analyst e User Persona della Scoperta; revisori dei lavori SD2; revisori della classe di rischio (architettura, sicurezza, privacy, legale, Revisore AI, Security Officer) |
| SD4 | solo il Manager AI, unico ruolo a contatto con le persone; revisione piena dei lavori SD3 della Scoperta (Business Analyst, User Persona) e delle schede Do; solo controllo di forma sui testi del Revisore AI e del Security Officer, che arrivano al Manager umano senza filtro |
| SD5 | nessun ruolo: solo per promozione, dopo un Do con budget |

Regole.
1. Ogni Role Profile dichiara `seniority.ruolo` (= minima = massima). Il catalogo elenca i task con `seniority` (il livello del ruolo), `tipo`, `oracolo` e `classe_rischio`.
2. **Ripiego.** Un task fuori catalogo si esegue al livello del ruolo che lo esegue (Guida §7.1, «Fallback»). Il Coordinatore AI lo registra, propone di aggiungerlo al catalogo e riporta la quota di task fuori catalogo.
3. **Partecipazione al team.** Un run si attiva al livello del suo ruolo, o al gradino che la promozione dà. Un agente non sale per il solo motivo che un altro task del Work Package lo richiede.
4. **Revisore un livello sopra.** Il revisore o tester indipendente lavora un livello sopra l'esecutore. Il lavoro del livello più alto in uso lo verifica il Manager umano o un modello di un altro fornitore.
5. **Costo.** Lo Unit Cost si tara per livello e comprende la revisione.
6. Le configurazioni si **riverificano a ogni cambio di modello**. Un nome non più disponibile si sostituisce con il più vicino dello stesso livello, e il cambio si registra.

## 3. Scala della promozione

La promozione è una **rara eccezione**: la revisione deve costare poco rispetto all'esecuzione. I gradini sono passi di ragionamento sullo stesso motore e passi verso un motore più capace.

- Claude: haiku low, medium, high; sonnet low, medium, high; opus low, medium.
- Codex: luna low, medium, high; sol low, medium, high; astra low, medium.
- Fuori scala: xhigh, max e Fable, solo con un Do. Eccezione: il Manager AI (SD4), su Opus a sforzo `high`, senza Do (CR-035; CR-041, D-041-C); Fable 5.2 a sforzo `medium` resta un'alternativa da misurare sul banco.

I gradini sono in `seniority.json`, campo `scala`.

## 4. Diagnosi

Un fallimento per carenza di capacità è un oracolo che fallisce, una revisione che respinge per carenza di capacità o, senza oracolo, il disaccordo tra due run indipendenti. Il revisore registra la causa. Il Coordinatore AI agisce in quest'ordine.

| Causa | Azione |
|---|---|
| **I** ingresso: ordine di lavoro incompleto o ambiguo | si corregge, stesso gradino; non è promozione |
| **A** ambiente | si corregge, stesso gradino; non è promozione |
| **R** rifiuto del modello | Guida §14; non è promozione; l'azione non si riprova con un altro motore |
| **P** profondità: passi saltati, casi limite mancati | gradino di ragionamento sullo stesso motore |
| **C** capacità o conoscenza | motore più capace, solo se confermata da due fallimenti di natura diversa; nella classe di rischio subito |

Con un oracolo si ripete allo stesso gradino finché il costo delle ripetizioni resta sotto quello di un run al motore successivo. Nel dubbio fra rifiuto e incapacità è un rifiuto.

## 5. Revisione

1. **Prima l'oracolo.** Un controllo deterministico, i test o una rubrica fissata in anticipo si eseguono prima di ogni revisione.
2. **Poi la revisione a campione**, con regole di passaggio (ISO 2859-1): normale, rinforzata, ridotta.
3. **Classe di rischio: sempre 100%**, su un modello diverso da quello dell'esecutore.
4. Il livello di revisione è sempre un livello sopra (§2, regola 4).

## 6. Valori indicativi

Sono valori di partenza. Il mandato può fissarne di propri.

| Valore | Indicativo |
|---|---|
| Tetto delle promozioni | 5% dei run per ciclo |
| Soglia del costo degli errori | 50% dei token su almeno 3 run dello stesso tipo di task |
| Campionamento normale | 10% |
| Campionamento rinforzato | 100% dopo 2 campioni respinti su 5 |
| Ritorno a normale | dopo 5 campioni accettati |
| Campionamento ridotto | 2% con qualità stabile |
| Classe di rischio | sempre 100%, su un modello diverso |

Le soglie ISO 2859-1 sono da verificare. Fonte: `guidance/VALUES.md` 0.4.0 (candidata).

**Costo degli errori.** Si misura in token a ogni ciclo di governo (Guida §7.1, «Cost of errors»): i token spesi in run che non hanno prodotto un incremento accettato, in quota ai token del tipo di task. Il tempo non è un indicatore: conta il costo e la qualità, non le ore dell'agente.

**Alzare il livello di un ruolo.** Se il costo degli errori di un ruolo supera la soglia su 3 run e la causa non è l'ingresso, il Coordinatore AI alza il livello del ruolo di un gradino da solo, come porta a due vie. Informa il Manager umano nella Vista del Manager con indicatore, livello vecchio e nuovo, costo atteso. Può riabbassarlo nella retrospettiva se le prove mostrano qualità invariata a costo minore. Fa eccezione il livello del Coordinatore AI: non può diagnosticare e promuovere sé stesso, quindi lo alza l'Interprete, di un gradino per volta e dopo due stalli sullo stesso passo (review dei profili CR-033, C8).

## 7. File di attivazione

- Claude: `.claude/agents/<id>.md` con `name`, `description`, `model`, `effort`. Il Coordinatore AI può passare `model` ed `effort` alla singola invocazione.
- Codex: `~/.codex/<id>-<livello>.config.toml` con `model` e `model_reasoning_effort`; si sceglie con `codex --profile`.
- Copilot: `.github/agents/<id>.agent.md` con `name`, `description`, `model`. Formato esatto del nome: da verificare.

## 8. Chi modifica la mappa

Il gruppo di lavoro DevSecOps & Tooling propone le modifiche alla mappa. L'Autore le accetta via RFC (Guida §7.1). Ogni modifica passa dal registro Scope Management, ha una voce di changelog e una revisione indipendente del diff. I valori della sezione 6 si modificano nel mandato del progetto o con una RFC.
