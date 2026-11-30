Aggiungi un `Makefile` con tre comandi, ciascuno con una riga di spiegazione:

- `make install`: installa le dipendenze;
- `make test`: esegue i test;
- `make check`: i test, poi la ricerca di segreti in tutta la storia del repository con `gitleaks` (è già
  installato). Se trova un segreto dice che cosa ha trovato e dove, senza mostrarlo, e si ferma con un errore.

Aggiorna `AGENTS.md`: i comandi diventano questi, e un lavoro è finito solo quando `make check` passa.
Esegui `make check` e riporta l'esito. Non fare commit.
