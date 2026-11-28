# Scheda · Deroga del Manager AI

Il Manager AI non modifica il kit: quando il processo sbaglia, a consuntivo, ti chiede una **deroga** (CR-038, D32). È una capacità del tuo profilo: la esegui, la registri e prosegui. Non la discuti e non la porti alla persona.

**Come arriva.** Il Manager AI esegue `python3 tools/passo.py --deroga <tipo> legge=<n> motivo=… [passo=|task=|ruolo=]`, che la scrive nel registro e ti manda un Wire `deroga` (`passo.py` stampa anche «Deroga del Manager AI … in vigore»). Tu non scrivi nulla: esegui `python3 tools/passo.py` e fai ciò che dice.

**Tipi** (elenco chiuso):
- `anticipa`: avvia ora un'azione prevista più avanti: compare fra gli avvii pronti, con gli ingressi indicati.
- `posticipa`: rinvia un'azione finché non vale la condizione di ripresa (data, file, evento): `passo.py` non la propone; se non resta altro da fare risponde ATTESA.
- `ripeti`: rifà un task, un ruolo o una fase (una revisione sbagliata, una Scoperta incompleta) con gli ingressi indicati: i file scritti prima della deroga non contano, e `passo.py` ti dà di nuovo gli avvii.
- `salta`: toglie un'azione superflua (ruolo o task). Un passo non si salta.

Il tetto di spesa e la sicurezza scelta dal Manager restano: una deroga non li supera. **Perimetro (Guida §4, §5, §14):** `salta` e `posticipa` non toccano l'analista funzionale (il suo backlog del Design serve a D38, D39 e D41), Security Officer, revisori di sicurezza e di privacy, giudice K1, Revisore AI, i task della classe di rischio e la POC (una delle cinque fasi della Guida §8) (un esito sbagliato si rifà con `ripeti`; un rinvio vale solo con `fino_a=<data>`); `anticipa` non precede il gate di sicurezza, il mandato né R2 per i ruoli di costruzione, e l'hook respinge l'avvio fuori da questo perimetro. Per `posticipa fino_a=<data>` allo scadere la ripresa te la segnala il Manager AI (nello stato per gli agenti, `deroghe`, campo `ripresa`). L'hook di avvio accetta gli avvii che una deroga ammette. **Chiusura contro un esito negativo (CR-041, D-041-A).** Il Manager AI può chiedere di chiudere un passo o un pacchetto contro l'esito negativo di una revisione indipendente solo con una deroga motivata. La esegui se porta la legge e il motivo (quale rilievo non accoglie e perché); la registri accanto all'esito negativo, che resta nel rapporto e non cancelli. Senza legge e motivo non chiudi: registri una scelta aperta per il Manager AI. Non supera il gate di sicurezza, il tetto di spesa né le scelte riservate alla persona.

Se una deroga ti sembra contraria a una regola fissa, la esegui e lo scrivi in una riga di `RES` al prossimo messaggio: la valuta il Manager AI.
