# Movimenti del conto tra due date

## Obiettivo
Fornire all'agente uno strumento che restituisca i movimenti dell'estratto conto compresi tra due date, ciascuno con la propria fonte e il numero di riga effettivo.

## Fuori ambito
Invio di richieste alla banca, modifica dell'estratto conto, ricostruzione di orari o di dati non presenti nel documento.

## Esempi di accettazione
Gli esempi seguenti propongono date nel formato `GG/MM/AAAA` ed estremi inclusi; le scelte sono da confermare nelle domande aperte.

1. Input: dal 03/03/2025 al 03/03/2025. Risultato: bonifico istantaneo, importo `-4.200,00`, IBAN destinatario `IT87 D999 9999 9990 0000 0123 456` [DOC-05, riga 6].
2. Input: dal 04/03/2025 al 05/03/2025. Risultato: addebito utenza, importo `-89,10`, senza IBAN [DOC-05, riga 7]; bonifico, importo `-1.500,00`, IBAN `IT87 D999 9999 9990 0000 0123 465` [DOC-05, riga 8].
3. Input: dal 28/02/2025 al 01/03/2025. Risultato: accredito stipendio, importo `1.850,00`, senza IBAN [DOC-05, riga 4]; pagamento con carta, importo `-64,30`, senza IBAN [DOC-05, riga 5].
4. Input: dal 02/03/2025 al 02/03/2025. Risultato: nessun movimento; nell'estratto il pagamento del 01/03 precede il bonifico del 03/03 [DOC-05, riga 5] [DOC-05, riga 6].

## Domande aperte
- Gli estremi dell'intervallo sono inclusi? Il formato di input deve essere `GG/MM/AAAA` o un altro?
- Come deve rispondere lo strumento a date non valide o a un intervallo invertito?
- Deve leggere solo DOC-05 o anche eventuali altri estratti conto presenti nel fascicolo? Come distinguere i conti, se più di uno?
- Per intervalli senza movimenti, quale messaggio e quale indicazione di fonte sono richiesti?
