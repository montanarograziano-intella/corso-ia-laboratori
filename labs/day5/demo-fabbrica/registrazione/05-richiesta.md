Le richieste di merge arrivano anche quando nessuno le aspetta. Scrivi una terza skill in
`.agents/skills/posta-in-arrivo/SKILL.md`, stesso formato. Si avvia a mano o a intervalli regolari.

- Con `glab` elenca le richieste di merge aperte del progetto e sceglie quelle che non hanno ancora un commento di
  revisione sulla versione corrente del ramo.
- Per ciascuna applica la skill `revisione` e pubblica i rilievi come un solo commento sulla richiesta. Il commento
  comincia con una riga fissa che dice che è una revisione automatica e a quale commit si riferisce: serve a non
  rivedere due volte la stessa versione.
- Non approva, non fa il merge, non chiude e non modifica il ramo. Alla fine dice alla persona quali richieste
  aspettano una sua decisione.

Se serve un piccolo script di appoggio, mettilo nella cartella della skill. Una pagina. Aggiungi una riga in
`AGENTS.md`. Non fare commit.
