Revisione automatica del commit a25dfc6b4695af76a403fb55ae0bb61b6bcfca6e

Nessun rilievo bloccante. Specifica, test e regole di AGENTS.md rispettati: i 4 esempi di accettazione hanno un test e coincidono con DOC-05 (righe 4-8); ordine dei commit corretto (specifica e test prima del codice); `make test` 17 passati e gitleaks senza segreti, eseguiti su una copia del ramo.

[da correggere] strumenti.py, ciclo di lettura: la prima riga non vuota e non commento viene scartata come intestazione senza controllarla. Se manca l'intestazione, il primo movimento sparisce in silenzio, contro la specifica ("un movimento non si salta in silenzio").
Prova: DOC-05 sostituito con ("03/03/2025,Bonifico,10,", "04/03/2025,Altro,5,"); movimenti_conto dal 03/03/2025 al 03/03/2025 restituisce "nessun movimento nell'intervallo".

[suggerimento] agente.py:1, la docstring del modulo e AGENTS.md dicono "tre strumenti", ora sono quattro.

Provati senza problemi: date vuote, con spazi, con a capo o cifre non ASCII (messaggio "date non valide"); intervallo molto ampio (01/01/0001-31/12/9999); estremi inclusi.

**Verdetto**: Unibile dopo correzioni: l'intestazione assunta senza verifica può nascondere un movimento.
**Non verificato**: comportamento con un modello reale (le istruzioni dell'agente non citano lo strumento, quindi non è noto se lo userà), estratti diversi da DOC-05, esecuzione di `make check` sulla storia git completa (fatta sulla copia senza .git), limite di 25 richieste.
Parere automatico: approvazione e merge spettano a una persona.
