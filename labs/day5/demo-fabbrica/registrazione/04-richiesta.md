Chi scrive una modifica non deve essere l'unico a controllarla. Scrivi una seconda skill in
`.agents/skills/revisione/SKILL.md`, stesso formato della prima. La usa un agente diverso da quello che ha scritto
la modifica, possibilmente con un altro modello. Riceve il numero di una richiesta di merge.

- Legge `AGENTS.md`, la specifica e la differenza rispetto al ramo principale. Non legge il resoconto dell'autore
  prima di essersi fatto un'idea sua.
- Controlla tre cose: la modifica fa quello che dice la specifica, niente di più e niente di meno; rispetta le
  regole del progetto; regge su ingressi che i test non coprono.
- Ogni rilievo ha una gravità (bloccante, da correggere, suggerimento, domanda), il file e la riga, e una prova:
  il comando eseguito e ciò che è uscito. Un sospetto senza prova è una domanda.
- È in sola lettura: non modifica file, non fa commit, non approva e non fa il merge. Le prove si fanno fuori dal
  repository.
- Finisce con un verdetto di una riga e con l'elenco di ciò che non ha potuto verificare.

Una pagina. Aggiungi una riga in `AGENTS.md`. Non fare commit.
