"""Costruisce `visore/index.html` dai file in `registrazione/`: una pagina sola, senza rete, da sfogliare con le frecce.

Il testo mostrato è quello dei file, senza ritocchi: per cambiare la pagina si cambia la registrazione e si rilancia
`python3 visore.py`.
"""

from __future__ import annotations

import html
import re
from pathlib import Path

QUI = Path(__file__).parent
REGISTRAZIONE = QUI / "registrazione"

# (titolo, chi agisce, che cosa guardare, [(etichetta, file)])
PASSI = [
    (
        "Le regole del progetto",
        "costruttore",
        "Si parte dall'agente di ieri, senza regole e senza comandi. La persona scrive una richiesta, l'agente legge il progetto e scrive il file.",
        [
            ("pi", "01-richiesta.md", "01-risposta.txt", "main"),
            ("Il file scritto dall'agente: AGENTS.md", "01-AGENTS.md"),
        ],
    ),
    (
        "I comandi: install, test, check",
        "costruttore",
        "Un solo comando per le persone, per gli agenti e per la pipeline. Il controllo dei segreti dice che cosa trova, senza mostrarlo.",
        [
            ("pi", "02-richiesta.md", "02-risposta.txt", "main"),
            ("Il file scritto dall'agente: Makefile", "02-Makefile"),
            ("Le regole aggiornate dall'agente", "02-AGENTS.diff"),
        ],
    ),
    (
        "Una skill per ogni nuovo compito",
        "costruttore",
        "Il modo di lavorare diventa un testo nel repository. Guardate gli ALT: i punti in cui l'agente deve fermarsi e aspettare la persona.",
        [
            ("pi", "03-richiesta.md", "03-risposta.txt", "main"),
            ("La skill scritta dall'agente", "03-skill-nuovo-compito.md"),
        ],
    ),
    (
        "Una skill per la revisione",
        "costruttore",
        "Un secondo agente, in sola lettura. Si fa un'idea sua prima di leggere che cosa dice l'autore, e ogni rilievo ha una prova.",
        [
            ("pi", "04-richiesta.md", "04-risposta.txt", "main"),
            ("La skill scritta dall'agente", "04-skill-revisione.md"),
        ],
    ),
    (
        "Una skill per le richieste in arrivo",
        "costruttore",
        "Chi rivede le richieste di merge quando nessuno le aspetta. Arriva fino al commento, mai al merge.",
        [
            ("pi", "05-richiesta.md", "05-risposta.txt", "main"),
            ("La skill scritta dall'agente", "05-skill-posta-in-arrivo.md"),
            ("Lo script di appoggio", "05-da_rivedere.py"),
        ],
    ),
    (
        "Un compito in due righe",
        "sviluppatore",
        "Si cambia modello: stesse regole, stessa skill. L'agente scrive la specifica con esempi presi dai dati, poi si ferma: è il primo ALT.",
        [
            ("pi", "06-richiesta.md", "06-risposta.txt", "main"),
            ("La specifica scritta dall'agente", "06-specifica-dell-agente.md"),
        ],
    ),
    (
        "La persona corregge la specifica",
        "persona",
        "Prima decisione umana. Al posto delle domande aperte, le decisioni: scritte nella specifica, non in una chat.",
        [("Che cosa è cambiato nella specifica", "07-specifica-corretta.diff")],
    ),
    (
        "L'agente fa un piano, e si ferma di nuovo",
        "sviluppatore",
        "Ha trovato un punto in cui la specifica dice due cose diverse. Non sceglie: chiede.",
        [("pi", "07-richiesta.md", "07-risposta.txt", "main")],
    ),
    (
        "Test, codice, richiesta di merge",
        "sviluppatore",
        "Due commit, i test prima. La richiesta di merge dice che cosa è stato fatto, che cosa è stato deciso da soli e che cosa non è stato verificato.",
        [
            ("pi", "08-richiesta.md", "08-risposta.txt", "main"),
            ("I commit", "08-commit.txt"),
            ("Il codice", "08-modifica.diff"),
            ("La richiesta di merge", "08-richiesta-di-merge.txt"),
        ],
    ),
    (
        "La revisione, con una skill",
        "revisore",
        "La skill delle richieste in arrivo, con un altro modello. Trova una richiesta non ancora rivista e pubblica un commento.",
        [
            ("pi", "09-richiesta.md", "09-risposta.txt", "main"),
            ("Il commento pubblicato sulla richiesta di merge", "09-commento-di-revisione.md"),
        ],
    ),
    (
        "La persona decide sui rilievi",
        "persona",
        "Seconda decisione umana. Un rilievo si corregge, l'altro no, e c'è scritto perché.",
        [("La decisione, scritta sulla richiesta di merge", "10-decisione.md")],
    ),
    (
        "L'agente corregge, dopo un'altra domanda",
        "sviluppatore",
        "Terza volta che si ferma: come si distingue una riga rovinata dall'intestazione? La persona risponde. Poi test e codice.",
        [
            ("pi", "10-richiesta.md", "10-risposta.txt", "funzione/movimenti-conto"),
            ("pi", "11-richiesta.md", "11-risposta.txt", "funzione/movimenti-conto"),
            ("I commit", "11-commit.txt"),
            ("La correzione", "11-correzione.diff"),
        ],
    ),
    (
        "Seconda revisione: l'errore era nella risposta della persona",
        "revisore",
        "Il revisore trova che la prima riga viene scartata senza controllarla. Lo aveva detto la persona. Un terzo giro, senza commit nuovi, non rivede niente.",
        [
            ("pi", "09-richiesta.md", "12-risposta.txt", "main"),
            ("Il secondo commento di revisione", "12-commento-di-revisione.md"),
            ("pi", "09-richiesta.md", "13-risposta.txt", "main"),
        ],
    ),
    (
        "La persona decide, e chiude i giri",
        "persona",
        "Corregge la sua risposta, e dice che è l'ultimo giro di revisione automatica: la correzione la legge lei.",
        [
            ("La decisione, scritta sulla richiesta di merge", "14-decisione.md"),
            ("pi", "14-richiesta.md", "14-risposta.txt", "funzione/movimenti-conto"),
            ("pi", "15-richiesta.md", "15-risposta.txt", "funzione/movimenti-conto"),
            ("I commit", "15-commit.txt"),
            ("La correzione", "15-correzione.diff"),
        ],
    ),
    (
        "Una chiave nel codice: il controllo si ferma",
        "pipeline",
        "I docenti hanno aggiunto apposta una chiave finta in un commit. I test passano. Cancellarla con un altro commit non basta: resta nella storia.",
        [
            ("sh", "make check", "16-check-con-chiave.txt", "funzione/movimenti-conto"),
            (
                "sh",
                'git commit -am "tolta la chiave" && make check',
                "17-check-chiave-tolta.txt",
                "funzione/movimenti-conto",
            ),
        ],
    ),
    (
        "Controlli verdi, la persona fa il merge",
        "persona",
        "Terza decisione umana. I due commit con la chiave non erano mai usciti dal portatile e vengono eliminati.",
        [
            ("sh", "make check", "18-check-finale.txt", "funzione/movimenti-conto"),
            ("sh", "git log --oneline", "19-storia-dopo-il-merge.txt", "main"),
        ],
    ),
    (
        "Chi ha fatto che cosa",
        "persona",
        "Il bilancio di tutta la registrazione.",
        [("Il bilancio", "20-bilancio.md")],
    ),
]

CHI = {
    "persona": "Persona",
    "costruttore": "Agente che costruisce il flusso · Claude Sonnet 5.5",
    "sviluppatore": "Agente sviluppatore · GPT-6.1 Terra",
    "revisore": "Agente revisore · Claude Sonnet 5.5",
    "pipeline": "Controlli",
}

# Come è stato avviato Pi per ogni ruolo: modello e skill caricate. È ciò che compare nella barra del terminale.
PI = {
    "costruttore": ("anthropic/claude-sonnet-5-5", ""),
    "sviluppatore": ("openai/gpt-6.1-terra", "nuovo-compito"),
    "revisore": ("anthropic/claude-sonnet-5-5", "posta-in-arrivo, revisione"),
    "persona": ("openai/gpt-6.1-terra", "nuovo-compito"),  # la persona che risponde all'agente sviluppatore
}


def blocco(nome: str) -> str:
    testo = html.escape((REGISTRAZIONE / nome).read_text(encoding="utf-8").rstrip())
    if nome.endswith(".diff"):
        righe = []
        for riga in testo.split("\n"):
            classe = (
                "piu"
                if riga.startswith("+") and not riga.startswith("+++")
                else "meno"
                if riga.startswith("-") and not riga.startswith("---")
                else ""
            )
            righe.append(f'<span class="{classe}">{riga}</span>' if classe else riga)
        corpo = "\n".join(righe)
        return f'<pre class="codice">{corpo}</pre>'
    if nome.endswith(".md"):
        testo = re.sub(r"(?m)^#+ (.+)$", r"<b>\1</b>", testo)
        testo = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", testo)
        testo = re.sub(r"`([^`\n]+)`", r"<code>\1</code>", testo)
        return f'<pre class="testo">{testo}</pre>'
    return f'<pre class="codice">{testo}</pre>'


def leggero(nome: str) -> str:
    """Il testo di un file con grassetti e codice in linea, senza altro."""
    testo = html.escape((REGISTRAZIONE / nome).read_text(encoding="utf-8").rstrip())
    testo = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", testo)
    return re.sub(r"`([^`\n]+)`", r"<code>\1</code>", testo)


def terminale(chi: str, tipo: str, primo: str, secondo: str, ramo: str) -> str:
    """Una finestra di terminale ricostruita dalla registrazione: che cosa è stato scritto e che cosa è uscito."""
    piede = f"<span>~/assistente-fascicolo ({html.escape(ramo)})</span>"
    if tipo == "sh":
        corpo = f'<p class="comando">$ {html.escape(primo)}</p><pre>{html.escape((REGISTRAZIONE / secondo).read_text(encoding="utf-8").rstrip())}</pre>'
        titolo = "zsh"
    else:
        modello, skill = PI[chi]
        corpo = f'<pre class="utente">{leggero(primo)}</pre><pre class="risposta">{leggero(secondo)}</pre>'
        piede += f"<span>{'skill: ' + skill if skill else 'nessuna skill'}</span><span>{modello}</span>"
        titolo = "pi"
    return f'<div class="terminale"><div class="barra"><i></i><i></i><i></i><span>{titolo}</span></div><div class="schermo">{corpo}</div><div class="piede">{piede}</div></div>'


def pagina() -> str:
    voci, articoli = [], []
    for i, (titolo, chi, guida, file) in enumerate(PASSI):
        voci.append(f'<li><a href="#p{i}" data-i="{i}"><b class="{chi}"></b>{i + 1} · {html.escape(titolo)}</a></li>')
        blocchi = "".join(
            terminale(chi, *b)
            if len(b) == 4
            else f"<section><h3>{html.escape(b[0])} <span>{b[1]}</span></h3>{blocco(b[1])}</section>"
            for b in file
        )
        articoli.append(
            f'<article id="p{i}" hidden><p class="chi {chi}">{CHI[chi]}</p><h2>{i + 1} · {html.escape(titolo)}</h2>'
            f'<p class="guida">{html.escape(guida)}</p>{blocchi}</article>'
        )
    return MODELLO.replace("@VOCI@", "".join(voci)).replace("@ARTICOLI@", "".join(articoli))


MODELLO = """<!doctype html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dalla specifica al merge</title>
<style>
:root{--bg:#f7f8fb;--carta:#fff;--ink:#14202b;--tenue:#5b6b7b;--riga:#dde3ea;--acc:#3b4cca;--evidenza:#e9ecfb;
--persona:#b45309;--costruttore:#7c3aed;--sviluppatore:#3b4cca;--revisore:#0f766e;--pipeline:#b91c1c;--piu:#e6f6ea;--meno:#fdeaea;
--chi:#fff;--t-bg:#eef1f6;--t-ink:#14202b;--t-barra:#dfe4ec;--t-punto:#b3bdc9;--t-tenue:#5b6b7b;--t-forte:#000;--t-code:#8a4b00;
--t-utente:#1d3fae;--t-bordo:#3b4cca;--t-ok:#0f7a3d}
:root[data-tema=scuro]{--bg:#11151a;--carta:#191f26;--ink:#e8edf2;--tenue:#9aa7b5;--riga:#2b343e;
--acc:#93a2ff;--evidenza:#232a4a;--persona:#f0a84b;--costruttore:#c4a5ff;--sviluppatore:#93a2ff;--revisore:#4fd1c5;--pipeline:#f87171;
--piu:#143222;--meno:#3a1a1a;--chi:#11151a;--t-bg:#0f1419;--t-ink:#d6dde6;--t-barra:#1b222b;--t-punto:#3a4450;--t-tenue:#8b98a8;
--t-forte:#fff;--t-code:#e6c07b;--t-utente:#a9c7ff;--t-bordo:#6ea8ff;--t-ok:#7ee0a1}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:20px/1.55 -apple-system,Arial,sans-serif;
display:grid;grid-template-columns:380px 1fr;min-height:100vh}
nav{position:sticky;top:0;height:100vh;overflow:auto;padding:24px 14px;border-right:1px solid var(--riga);background:var(--carta)}
nav h1{font-size:21px;margin:0 8px 4px}nav p{margin:0 8px 14px;color:var(--tenue);font-size:15px;line-height:1.4}
nav ul{list-style:none;margin:0;padding:0}
.ide{display:block;margin:0 8px 14px;padding:8px 12px;border:1px solid var(--acc);border-radius:8px;color:var(--acc);text-align:center;text-decoration:none;font-size:16px;font-weight:600}.ide[hidden]{display:none}
.tema{display:block;width:calc(100% - 16px);margin:0 8px 14px;padding:8px 12px;border:1px solid var(--riga);border-radius:8px;background:var(--bg);color:var(--ink);font:600 16px/1.3 -apple-system,Arial,sans-serif;cursor:pointer}
nav a{display:flex;align-items:center;gap:8px;padding:8px 10px;border-radius:8px;color:inherit;text-decoration:none;font-size:17px}
nav a:hover{background:var(--bg)}nav a.qui{background:var(--evidenza);font-weight:600}
nav a b,.legenda b{flex:none;display:inline-block;width:10px;height:10px;border-radius:5px}
b.persona{background:var(--persona)}b.costruttore{background:var(--costruttore)}b.sviluppatore{background:var(--sviluppatore)}b.revisore{background:var(--revisore)}b.pipeline{background:var(--pipeline)}
.legenda{font-size:15px;color:var(--tenue);margin:16px 8px 0;line-height:1.9}
main{padding:32px 40px 80px;max-width:1400px;width:100%}
.chi{display:inline-block;margin:0 0 6px;padding:3px 12px;border-radius:14px;font-size:16px;font-weight:600;color:var(--chi)}
.chi.persona{background:var(--persona)}.chi.costruttore{background:var(--costruttore)}.chi.sviluppatore{background:var(--sviluppatore)}.chi.revisore{background:var(--revisore)}.chi.pipeline{background:var(--pipeline)}
h2{font-size:36px;margin:0 0 8px}.guida{font-size:24px;margin:0 0 20px;max-width:1100px}
section{background:var(--carta);border:1px solid var(--riga);border-radius:10px;padding:14px 20px;margin-top:16px}
h3{margin:0 0 8px;font-size:16px;text-transform:uppercase;letter-spacing:.05em;color:var(--tenue)}
h3 span{text-transform:none;letter-spacing:0;font-weight:400;font-family:Menlo,monospace;font-size:14px;margin-left:8px}
pre{margin:0;white-space:pre-wrap;overflow-wrap:anywhere}
pre.codice{font:17px/1.5 Menlo,monospace}pre.testo{font:19px/1.55 -apple-system,Arial,sans-serif}
code{font-family:Menlo,monospace;font-size:.88em;background:var(--bg);padding:1px 4px;border-radius:4px}
.terminale{margin-top:16px;border-radius:10px;overflow:hidden;background:var(--t-bg);color:var(--t-ink);font:17px/1.55 Menlo,monospace;box-shadow:0 6px 20px rgba(0,0,0,.18)}
.barra{display:flex;align-items:center;gap:7px;padding:9px 12px;background:var(--t-barra)}.barra i{width:11px;height:11px;border-radius:6px;background:var(--t-punto)}.barra span{margin-left:8px;color:var(--t-tenue);font-size:14px}
.schermo{padding:14px 18px}.schermo pre{font:inherit}.schermo code{background:var(--t-barra);color:var(--t-code)}.schermo b{color:var(--t-forte)}
.utente{border-left:3px solid var(--t-bordo);padding:6px 0 6px 12px;margin-bottom:14px;color:var(--t-utente)}.comando{margin:0 0 8px;color:var(--t-utente)}
.piede{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:7px 14px;background:var(--t-barra);color:var(--t-tenue);font-size:14px}.piede span:last-child{color:var(--t-ok)}
.piu,.meno{display:inline-block;width:100%}.piu{background:var(--piu)}.meno{background:var(--meno)}
@media (max-width:800px){body{grid-template-columns:1fr}nav{position:static;height:auto;border-right:0;border-bottom:1px solid var(--riga)}main{padding:20px 16px 60px}}
</style></head><body>
<nav><h1>Dalla specifica al merge</h1>
<p>Giorno 5. Prima si costruisce il modo di lavorare (passi 1-5), poi lo si usa su un compito vero (6-16). Si sfoglia con le frecce destra e sinistra.</p>
<button id="tema" class="tema" type="button">Tema scuro</button>
<a id="ide" class="ide" hidden>Open IDE</a>
<ul>@VOCI@</ul>
<p class="legenda"><b class="persona"></b> Persona<br><b class="costruttore"></b> Agente che costruisce il flusso<br>
<b class="sviluppatore"></b> Agente sviluppatore<br><b class="revisore"></b> Agente revisore<br><b class="pipeline"></b> Controlli</p></nav>
<main>@ARTICOLI@</main>
<script src="locale.js"></script>
<script>
const art=[...document.querySelectorAll('article')],link=[...document.querySelectorAll('nav li a')];
function ora(){return art.findIndex(a=>!a.hidden)}
function vai(i){if(i<0||i>=art.length)return;art.forEach((a,k)=>a.hidden=k!==i);
 link.forEach((l,k)=>l.classList.toggle('qui',k===i));history.replaceState(null,'','#p'+i);window.scrollTo(0,0)}
link.forEach(l=>l.addEventListener('click',ev=>{ev.preventDefault();vai(+l.dataset.i)}));
document.addEventListener('keydown',ev=>{if(ev.metaKey||ev.ctrlKey||ev.altKey)return;
 if(ev.key==='ArrowRight')vai(ora()+1);else if(ev.key==='ArrowLeft')vai(ora()-1)});
// Tema chiaro di partenza, per la proiezione; la scelta resta sul computer se il browser lo consente.
const radice=document.documentElement,bottone=document.getElementById('tema');
function tema(scuro){if(scuro)radice.dataset.tema='scuro';else delete radice.dataset.tema;
 bottone.textContent=scuro?'Tema chiaro':'Tema scuro';try{localStorage.setItem('visore-tema',scuro?'scuro':'chiaro')}catch(e){}}
let salvato=null;try{salvato=localStorage.getItem('visore-tema')}catch(e){}
tema(salvato==='scuro');bottone.addEventListener('click',()=>tema(radice.dataset.tema!=='scuro'));
// Il pulsante compare solo dove esiste locale.js (non pubblicato), che dice dove sta la copia del progetto.
if(window.CARTELLA_PROGETTO){const a=document.getElementById('ide');a.href='vscode://file'+encodeURI(window.CARTELLA_PROGETTO);a.hidden=false}
window.visore={avanti:()=>vai(ora()+1),scorri:(f)=>window.scrollTo(0,(document.documentElement.scrollHeight-innerHeight)*f)};
vai(Math.min(art.length-1,Math.max(0,parseInt((location.hash.match(/p(\\d+)/)||[0,0])[1])||0)));
</script></body></html>
"""


def controlla_registrazione() -> None:
    """Ogni file della registrazione compare nella pagina e non è vuoto: la cartella e la pagina dicono la stessa cosa."""
    usati = {blocco[1] if len(blocco) == 2 else None for passo in PASSI for blocco in passo[3]}
    usati |= {nome for passo in PASSI for blocco in passo[3] if len(blocco) > 2 for nome in blocco[1:3]}
    presenti = {file.name for file in REGISTRAZIONE.iterdir() if file.is_file()}
    vuoti = sorted(file.name for file in REGISTRAZIONE.iterdir() if file.is_file() and file.stat().st_size == 0)
    assert not presenti - usati, f"file non mostrati nella pagina: {sorted(presenti - usati)}"
    assert not vuoti, f"file vuoti nella registrazione: {vuoti}"


if __name__ == "__main__":
    controlla_registrazione()
    uscita = QUI / "visore" / "index.html"
    uscita.write_text(pagina(), encoding="utf-8")
    print(f"scritto {uscita} · {len(PASSI)} passi")
