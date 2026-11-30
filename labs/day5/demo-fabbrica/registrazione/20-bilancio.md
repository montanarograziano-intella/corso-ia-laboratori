# Chi ha fatto che cosa

## Costruire il flusso (passi 1-5)

| | Persona | Agente |
|---|---|---|
| Richieste scritte | 5, da cinque a quindici righe ciascuna | |
| File prodotti | | 6: le regole, i comandi, tre skill, uno script (236 righe) |
| Controllo | Ha letto ogni file prima del commit, ha eseguito `make check` | |

## Usare il flusso su un compito (passi 6-16)

| | Persona | Agente sviluppatore | Agente revisore |
|---|---|---|---|
| Richiesta | 2 righe | | |
| Specifica | Ha risposto a 4 domande aperte, 9 righe | L'ha scritta, con 4 esempi presi dai dati | |
| Domande dell'agente | 3 risposte | Si è fermato 3 volte invece di scegliere | |
| Test e codice | 0 righe | 6 commit: da 2 a 19 test, uno strumento nuovo | |
| Revisione | 2 decisioni scritte sulla richiesta di merge | | 2 revisioni, 4 rilievi con la prova |
| Controlli | Ha rieseguito `make check` a ogni passo | | |
| Merge | Lo ha deciso lei | Mai | Mai |

## Che cosa resta alla persona

- Dire che cosa si vuole, e correggere la specifica.
- Rispondere quando l'agente si ferma. Una delle tre risposte era troppo larga: l'ha fatto notare il revisore.
- Decidere quali rilievi correggere, e quando smettere di far rivedere.
- Decidere il merge.

Nessuna riga di codice e nessun test sono stati scritti a mano.
