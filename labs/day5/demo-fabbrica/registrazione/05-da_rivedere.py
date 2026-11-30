#!/usr/bin/env python3
"""Elenca le richieste di merge aperte senza revisione automatica sul commit corrente.

Uscita: una riga per richiesta, `iid<TAB>sha<TAB>titolo`. Solo lettura.
Errore (codice diverso da 0) se `glab` fallisce o se l'elenco potrebbe essere troncato.
"""

import json
import subprocess
import sys

PREFISSO = "Revisione automatica del commit "
PAGINA = 100


def glab_api(percorso: str) -> list[dict]:
    esito = subprocess.run(["glab", "api", percorso], capture_output=True, text=True)
    if esito.returncode != 0:
        sys.exit(f"glab api {percorso} fallito: {esito.stderr.strip()}")
    dati = json.loads(esito.stdout)
    if len(dati) >= PAGINA:
        sys.exit(f"Troppi risultati per {percorso}: elenco forse troncato, mi fermo.")
    return dati


def gia_rivista(iid: int, sha: str) -> bool:
    note = glab_api(f"projects/:id/merge_requests/{iid}/notes?per_page={PAGINA}")
    riga_attesa = PREFISSO + sha
    return any(not n.get("system") and n.get("body", "").split("\n", 1)[0].strip() == riga_attesa for n in note)


def main() -> None:
    for mr in glab_api(f"projects/:id/merge_requests?state=opened&per_page={PAGINA}"):
        sha = mr["sha"]
        if not gia_rivista(mr["iid"], sha):
            titolo = mr["title"].replace("\t", " ").replace("\n", " ")
            print(f"{mr['iid']}\t{sha}\t{titolo}")


if __name__ == "__main__":
    main()
