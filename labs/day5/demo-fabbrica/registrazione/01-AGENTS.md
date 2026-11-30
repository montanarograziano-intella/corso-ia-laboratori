# AGENTS.md

## Che cos'è
Assistente per un investigatore che lavora su un fascicolo: cerca nei documenti, li legge, prepara un'email. È un agente basato su `pydantic-ai`, con tre strumenti e un limite di 25 richieste al modello per esecuzione. I dati in `dati/fascicolo/` sono sintetici (uso didattico). Python 3.12 o superiore, gestito con `uv`.

## Installazione e test
```
uv sync            # installa dipendenze e gruppo dev (pytest)
uv run pytest      # esegue i test in tests/
```
I test non usano il modello: non servono chiavi API.

## Dove stanno le cose
| Percorso | Contenuto |
|---|---|
| `agente.py` | Agente, istruzioni, esposizione degli strumenti, `esegui()` con il limite di passi |
| `strumenti.py` | Funzioni chiamabili dall'agente (`cerca_nel_fascicolo`, `leggi_documento`, `invia_email`) e `Contesto` |
| `fascicolo.py` | Caricamento dei documenti `DOC-*`, ricerca per parole chiave, estrazione degli eventi |
| `traccia.py` | Traccia dell'esecuzione, un oggetto JSON per riga, in sola aggiunta |
| `dati/fascicolo/` | Documenti sintetici; l'identificativo è il prefisso del nome file (`DOC-07`) |
| `tests/` | Test con pytest |
| `docs/specifiche/` | Specifiche di partenza (da creare se manca) |

Note: `invia_email` non invia nulla, scrive un file nella posta in uscita. `lavoro/` e `.env` sono ignorati da git. Nel fascicolo manca `DOC-09`: non è un errore del caricamento.

## Regole di lavoro
1. **Italiano**: nomi, commenti e messaggi sono in italiano.
2. **Fonti**: ogni strumento dell'agente restituisce testo, e ogni dato porta la fonte nella forma `[DOC-05, riga 6]`.
3. **Specifica prima di tutto**: si parte da una specifica in `docs/specifiche/`. Se è ambigua o contraddice i dati, ci si ferma e si chiede.
4. **Test prima del codice**: i test nascono dagli esempi di accettazione della specifica; poi si scrive il codice.
5. **Niente segreti**: nessuna chiave, password o dato reale nel repository (chiavi in `.env`, già ignorato).
6. **Commit piccoli**, con un messaggio che dice che cosa cambia.
