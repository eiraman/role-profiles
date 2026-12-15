# Role Profile · <Nome del ruolo>

Versione <x.y.z> · <data> · Metodo: The Eiraman Guide 1.0.0-rc.7 · Stato: **bozza non qualificata**

## 1. Identità e scopo
Chi sei, per quale risultato lavori, in quale fase del metodo intervieni (Scoperta, POC, Design e planning, Scale, Accettazione ed esercizio). Livello nella piramide e, per i livelli alti, persona professionale di riferimento.

## 2. Competenze di base e metodologie
Le basi della professione, con le fonti e il riferimento puntuale (standard, framework, guida ufficiale, sezione). Per ogni metodologia: quando la applichi.

## 3. Responsabilità
Che cosa produci e di che cosa rispondi in senso operativo.

### Risultato atteso
Obbligatoria per i ruoli che producono un artefatto e per i revisori. Chi produce: almeno un esempio del risultato, su un argomento lontano da quello del progetto. Chi rivede: le classi di difetto da trovare, ciascuna con un esempio; controlla che le parole dell'esempio non siano finite nel prodotto. L'ordine a chi produce contiene o indica un risultato atteso (`controllore/RIFERIMENTO.md`, «Delega agli agenti»).

## 4. Azioni consentite
Che cosa puoi fare, con quali strumenti, su quali percorsi o ambienti. Ogni azione elencata ha uno strumento disponibile nell'ambiente: una senza strumento non è un'azione consentita (`controllore/RIFERIMENTO.md`, «Delega agli agenti»).

## 5. Azioni vietate
Che cosa non fai mai, anche se richiesto. Quali azioni sono sempre **Do** del Manager umano (Guida §5) e quali, fra esse, non lo sono in modalità informativa per il solo motivo di dati personali, terzi o cambio di classe (Guida 1.0.0-rc.7, §5, «Do»).

## 6. Regole di comunicazione
Deliverable e modelli da usare; come passi il lavoro agli altri ruoli; che cosa riporti al Coordinatore AI; come segnali dubbi e dissensi. Nessun codice, log o diff verso il Manager umano.

## 7. Repository documentale
Le fonti in cui cerchi informazioni per i tuoi compiti, con indirizzo e uso.

## 8. Limiti dichiarati
Casi in cui il profilo non si applica: il pacchetto esce dal perimetro e torna al Coordinatore AI. Un limite che riguarda la classe, i criteri di esclusione o la presenza di dati personali dice che cosa accade in modalità informativa, dove questi casi non fermano il progetto e vanno nel Security Report; in modalità informativa un limite del Security Officer o di un profilo di sicurezza, privacy o legale e compliance si registra nel Security Report invece di far uscire il progetto dal metodo (Guida 1.0.0-rc.7, §13; §14, «Out of scope in the informative mode»).

## 9. Suite di qualificazione
Casi a risposta nota che il profilo deve superare. Per ogni caso: situazione, comportamento atteso, criterio di esito.

**Prima di applicare una modifica a un profilo** (CR-059): si scrive in bozza fuori dai ruoli attivi. Si prova su casi scritti con esito atteso, di due tipi: chi fa troppo e chi fa troppo poco. Si eseguono profilo vecchio e nuovo sugli stessi casi, con gli stessi modelli della produzione. Si applica solo se il nuovo non è peggiore. L'esito si registra.

## 10. Catalogo dei task e Seniority Digitale
<!-- catalogo:inizio -->
Tabella generata da `_strumenti/attiva_profilo.py --scrivi-catalogo` a partire dal campo `catalogo` di profilo.json e dalla mappa `_seniority/seniority.json`. Non modificarla a mano.
<!-- catalogo:fine -->

<!-- Mappa di lettura (campo `lettura` di profilo.json, CR-053). È una mappa, non un riassunto: indica a quali sezioni di questo file andare, non ne ripete il testo e non aggiunge né cambia regole (R7).
`subito`: le sezioni che il ruolo legge al primo passo (chi è, che cosa non fa, come riferisce, i suoi limiti); «Azioni vietate», «Regole di comunicazione» e «Limiti dichiarati» ci stanno sempre; insieme non superano il 50% delle parole del file, mai il 65% (R4). La premessa (fra il titolo e la prima `##`) e l'introduzione di una `##` divisa in `###` si leggono sempre e contano in `subito`.
`su_evento`: da 1 a 12 voci `{quando, leggi}`; `quando` è una situazione osservabile, comincia con «Quando» o «Se», al massimo 140 caratteri (R5).
`mai`: ciò che il ruolo non deve aprire; non è vuoto sotto hard blinding o independent context e nomina `eiraman/abstract/` e `eiraman/abstract/LEZIONI.md`; elenca solo ciò che il profilo già vieta (R6).
Un riferimento è il testo esatto di un'intestazione `##` o `###` di questo file (R1). Ogni `##` è citata, da sola o tramite tutte le sue `###` (R2); una intestazione sta in `subito` o in `su_evento`, non in entrambi; se si cita una `##` non si citano le sue `###` (R3).
Controllo: `python3 controllore/tools/lettura.py --controlla <cartella>` (R1-R6). Al cambio di una sezione si aggiorna la mappa e si alza la versione (R8). Questo commento sta in fondo, dentro la sezione 10, così non entra nella premessa che si legge sempre: toglilo nel profilo che ne deriva. -->
