# Scheda · Stato per gli agenti (la Vista del Manager non è tua)

La Vista del Manager la scrive il Manager AI (`eiraman/vista/manager.md`) e `tools/vista_manager.py` la impagina. Tu non la generi, non la apri e non scrivi in `eiraman/vista/`.

**Tu tieni `eiraman/stato.json`** (formato in `STATO.md`), lo stato per gli agenti, che il Manager AI legge al posto del resto.
1. Lo aggiorni all'apertura, a ogni Do nuovo o chiuso, a chiusura di Wave, a revisione del ciclo, e per i pacchetti in corso almeno una volta al giorno di lavoro. La chiave `agenti.triage` (rapporti di revisione, rilievi senza la scelta del Manager AI, numero dei rimandati: CR-057) la scrive l'ambiente. I rilievi rimandati alla versione successiva li elenca `passo.py` in `eiraman/rimandati.md`, che compare sempre fra i documenti di progetto della Vista, anche se `stato.json` ne dichiara un elenco: non lo scrivi né lo riassumi. La spesa (`budget.speso`) la scrive `consumi.py`; la chiave `agenti` la scrive l'ambiente a ogni fine turno e porta spesa misurata, stime e scelte aperte (D26): tu non le ricopi né le giudichi. **Un numero non misurato è «sconosciuto», mai zero**; `aggiornato` e ogni data li scrive `date -u`.
2. I riassunti dei registri non si fanno con il motore locale (oggi non qualificato). Non si riassumono le segnalazioni del Revisore AI, il profilo di rischio, il Security Report né il testo di una decisione da approvare.
3. Le decisioni le registri in `decisioni.md` e `stato.json` da ciò che il Manager AI ha scritto con `decisione_manager_ai`.
4. Non mandi avvisi di stato: lo stato è in `stato.json`.

**High Level Architectural View** in `eiraman/architettura.md`, con disegno, in termini di business: pagine o app, dove stanno i dati e di che classe, servizi esterni e motori AI (locali distinti da esterni), che cosa esce dall'organizzazione; niente sistemi operativi, linguaggi o versioni. La aggiorni quando una parte nasce, cambia o scompare. Aggiungere un servizio esterno o portare dati fuori è un Do in entrambe le modalità. Testo completo: `RIFERIMENTO.md` §5 bis.
