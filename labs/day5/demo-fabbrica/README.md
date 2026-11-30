# Costruire un modo di lavorare con gli agenti, e usarlo: la demo del giorno 5

Giorno 5, mattina, slide 63-65. Il docente mostra una registrazione in due parti:

- **Passi 1-5, costruire.** Si parte dall'agente del giorno 4, senza regole e senza comandi. Con cinque richieste
  un agente scrive le regole del progetto (`AGENTS.md`), i comandi (`Makefile`) e tre skill: come si porta avanti
  un compito, come si rivede una modifica, come si rivedono le richieste di merge in arrivo.
- **Passi 6-16, usare.** Da una richiesta di due righe fino al merge, con quelle regole e quelle skill: uno
  strumento nuovo per l'agente, che legge i movimenti dell'estratto conto.
- **Passo 17:** chi ha fatto che cosa.

## Come si usa

Aprire `visore/index.html` con un doppio clic. Non serve la rete, non serve un modello. Si sfoglia con le frecce
destra e sinistra. A ogni passo c'è la richiesta della persona, poi il file o la risposta dell'agente, da
commentare. Il colore dice chi agisce. Il pulsante in alto a sinistra passa dal tema chiaro, quello di partenza, al
tema scuro.

Per aprire il progetto della demo in VS Code dal visore: copiare il progetto sul proprio computer e scrivere in
`visore/locale.js` (non pubblicato) la riga `window.CARTELLA_PROGETTO = "/percorso/della/copia";`. Compare il
pulsante «Open IDE».

## Con che cosa è stata fatta

Registrazione del 17/11/2026, con un solo programma (Pi) e due modelli:

| Ruolo | Modello |
|---|---|
| Costruisce regole, comandi e skill | Claude Sonnet 5.5 |
| Sviluppa il compito | GPT-6.1 Terra |
| Rivede le richieste di merge | Claude Sonnet 5.5 |

Le regole e le skill sono le stesse per tutti e tre: stanno nel repository, non nel programma. Chi sviluppa e chi
rivede sono modelli diversi.

## Che cosa è vero e che cosa è preparato

Vero, non ritoccato:

- Le richieste della persona sono quelle inviate. I file, le risposte, i test, il codice e le revisioni sono
  degli agenti, come li hanno scritti. Ogni richiesta è stata fatta una volta sola.
- Le tre volte in cui l'agente sviluppatore si ferma a chiedere, e i rilievi delle due revisioni, non sono
  preparati.
- La richiesta di merge è vera, su un progetto GitLab privato creato per la registrazione. I commenti di
  revisione sono quelli pubblicati lì.
- Le uscite di `make check` sono quelle del comando.

Preparato dai docenti, e va detto in aula:

- La chiave finta del passo 15. È una stringa inventata, e il controllo non la mostra.
- Le decisioni della persona (specifica, rilievi, merge) le hanno prese i docenti.

Cambiato per la pubblicazione: l'indirizzo del server GitLab e il nome dell'utente sono sostituiti con nomi di
fantasia, e dai messaggi di commit della persona è tolto un numero di pratica interno.

Le finestre di terminale del visore sono ricostruite dal testo registrato: non sono fotografie dello schermo. Pi è
stato avviato una richiesta alla volta, senza la sua interfaccia. La barra in basso riporta la cartella, il ramo,
le skill caricate e il modello usati davvero. I comandi della persona ai passi 15 e 16 sono riassunti.

Non verificato: che i test fallissero prima del codice lo dice l'agente (l'ordine dei commit è verificato, l'uscita
dei test rossi non è stata salvata). Nessuno ha eseguito l'agente con un modello per vedere se usa lo strumento
nuovo.

Le risposte del modello Claude finiscono con una sezione «Blind spots»: viene dalle impostazioni dell'account con
cui è stata fatta la registrazione, non dalle regole del progetto.

## Rifare la pagina

`uv run visore.py` ricostruisce `visore/index.html` dai file in `registrazione/`, e si ferma se un file della
registrazione è vuoto o non compare nella pagina.
