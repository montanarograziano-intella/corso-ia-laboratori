Voglio che ogni compito su questo progetto segua sempre gli stessi passi, con qualunque agente e qualunque modello.
Scrivi una skill in `.agents/skills/nuovo-compito/SKILL.md` (formato Agent Skills: intestazione con `name` e
`description`, poi istruzioni dirette). La skill riceve una richiesta di una o due righe e guida questi passi:

1. Scrivere una specifica breve in `docs/specifiche/`, con esempi di accettazione presi dai dati veri del
   progetto, e fermarsi: la persona la legge e la corregge prima di tutto il resto.
2. Fare un piano e le domande. Se la specifica è ambigua o contraddice i dati, fermarsi e chiedere: non scegliere.
3. Su un ramo nuovo: prima i test dagli esempi (devono fallire), poi il codice, in commit separati.
4. `make check` deve passare. Poi aprire una richiesta di merge con `glab`, con una descrizione che dice che cosa
   è stato fatto, che cosa è stato deciso da soli e che cosa non è stato verificato.
5. Mai fare il merge: lo decide una persona.

Una pagina. Scrivi i punti in cui ci si ferma in modo che non si possano saltare. Aggiungi una riga in `AGENTS.md`
che dice che la skill esiste. Non fare commit.
