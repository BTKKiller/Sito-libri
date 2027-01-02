"""Genera le pagine del sito da src/dati.json.

Uso: python3 src/build.py   (dalla cartella principale del repository)
Le pagine HTML vengono scritte nella cartella principale, che GitHub Pages pubblica.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATI = json.loads((ROOT / "src" / "dati.json").read_text(encoding="utf-8"))
SITO = DATI["sito"]
AUTORI = {a["id"]: a for a in DATI["autori"]}
LIBRI = DATI["libri"]

e = html.escape

MENU = [
    ("index.html", "Home"),
    ("catalogo.html", "Catalogo"),
    ("novita.html", "Novità"),
    ("autori.html", "Autori"),
    ("app.html", "La nostra app"),
    ("pubblica.html", "Pubblica con noi"),
    ("chi-siamo.html", "Chi siamo"),
]


def statistiche():
    codice = SITO.get("goatcounter")
    if not codice:
        return ""
    return (f'<script data-goatcounter="https://{e(codice)}.goatcounter.com/count" '
            'async src="//gc.zgo.at/count.js"></script>')


def evento(prefisso, testo):
    slug = "".join(c if c.isalnum() else "-" for c in testo.lower()).strip("-")
    while "--" in slug:
        slug = slug.replace("--", "-")
    return f"{prefisso}-{slug}"


def pagina(file, titolo, corpo, descrizione=None, lingua="it"):
    ml = mailerlite_script() if 'class="ml-embedded"' in corpo else ""
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == file else ""}>{e(nome)}</a>'
        for href, nome in MENU
    )
    titolo_completo = SITO["nome"] if file == "index.html" else f"{titolo} · {SITO['nome']}"
    desc = descrizione or SITO["motto"]
    return f"""<!DOCTYPE html>
<html lang="{lingua}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="p:domain_verify" content="30fe91782f3455f085bf6044c31de18c"/>
<title>{e(titolo_completo)}</title>
<meta name="description" content="{e(desc)}">
<link rel="stylesheet" href="assets/stile.css">
<link rel="icon" href="assets/icona.svg" type="image/svg+xml">
{statistiche()}
{ml}
</head>
<body>
<header class="testata">
  <div class="contenitore testata-riga">
    <a class="logo" href="index.html"><span class="logo-segno" aria-hidden="true">B</span>{e(SITO["nome"])}</a>
    <nav class="menu" aria-label="Menu principale">{nav}</nav>
  </div>
</header>
<main>
{corpo}
</main>
<footer class="piede">
  <div class="contenitore suggerimenti">
    <div>
      <h2>Hai un suggerimento?</h2>
      <p>Un'idea per migliorare il sito o un libro da consigliare? Scrivici, leggiamo tutto.</p>
    </div>
    <a class="bottone bottone-secondario" href="mailto:{e(SITO.get("email", ""))}?subject=Suggerimento%20per%20{e(SITO["nome"].replace(" ", "%20"))}" data-goatcounter-click="suggerimento" data-goatcounter-title="Suggerimento">Mandaci un suggerimento</a>
  </div>
  <div class="contenitore piede-riga">
    <p>© {SITO["anno"]} {e(SITO["nome"])}. I libri si acquistano sui negozi dei rispettivi autori.</p>
    <p><a href="chi-siamo.html">Contatti</a> · {f'<a href="{e(SITO["youtube"])}" target="_blank" rel="noopener" data-goatcounter-click="youtube-piede" data-goatcounter-title="YouTube (piede)">YouTube</a> · ' if SITO.get("youtube") else ""}<a href="privacy.html">Privacy</a> · <a href="publish-in-italy.html" lang="en">Authors from abroad</a></p>
  </div>
</footer>
</body>
</html>
"""


def mailerlite_script():
    acc = SITO.get("mailerlite_account")
    if not acc:
        return ""
    return f"""<script>
(function(w,d,e,u,f,l,n){{w[f]=w[f]||function(){{(w[f].q=w[f].q||[]).push(arguments);}},l=d.createElement(e),l.async=1,l.src=u,
n=d.getElementsByTagName(e)[0],n.parentNode.insertBefore(l,n);}})(window,document,'script','https://assets.mailerlite.com/js/universal.js','ml');
ml('account', '{e(acc)}');
</script>"""


def blocco_newsletter():
    form = SITO.get("mailerlite_form")
    if not form:
        return ""
    return f"""<section class="contenitore sezione">
  <div class="newsletter">
    <div class="newsletter-testo">
      <h2>Avvisami delle novità</h2>
      <p>Lascia la tua email e ti scriviamo quando esce un libro nuovo o quando c'è un'offerta. Poche mail, niente pubblicità di altri. Puoi cancellarti quando vuoi.</p>
    </div>
    <div class="newsletter-modulo"><div class="ml-embedded" data-form="{e(form)}"></div></div>
  </div>
</section>
<script>
(function () {{
  // Traduce in italiano i testi del modulo MailerLite appena compare.
  var box = document.querySelector('.newsletter-modulo');
  function traduci() {{
    box.querySelectorAll('input[type="email"], input[name="fields[email]"]').forEach(function (i) {{ i.placeholder = 'La tua email'; }});
    box.querySelectorAll('.ml-form-embedSubmit button.primary').forEach(function (b) {{ if (b.textContent.trim() !== 'Iscrivimi') b.textContent = 'Iscrivimi'; }});
    box.querySelectorAll('.ml-form-embedContent').forEach(function (c) {{
      if (!c.classList.contains('ml-form-successContent') && !c.closest('.ml-form-successBody')) c.style.setProperty('display', 'none', 'important');
    }});
    box.querySelectorAll('h4, p').forEach(function (t) {{
      var x = t.textContent.trim();
      if (x === 'Newsletter' || x.indexOf('Signup for news') === 0) t.style.setProperty('display', 'none', 'important');
    }});
    box.querySelectorAll('.ml-form-embedSubmit button').forEach(function (b) {{
      b.style.setProperty('background-color', '#c8862a', 'important');
      b.style.setProperty('border-color', '#c8862a', 'important');
      b.style.setProperty('color', '#ffffff', 'important');
    }});
    var ok = box.querySelector('.ml-form-successContent');
    if (ok) {{
      var h = ok.querySelector('h4'), p = ok.querySelector('p');
      if (h && h.textContent !== 'Grazie!') h.textContent = 'Grazie!';
      if (p && p.textContent.indexOf('Controlla') !== 0) p.textContent = "Controlla la tua email: ti abbiamo scritto per confermare l'iscrizione.";
    }}
  }}
  new MutationObserver(traduci).observe(box, {{ childList: true, subtree: true }});
  traduci();
}})();
</script>"""


def copertina(libro):
    if libro.get("copertina"):
        return f'<img src="{e(libro["copertina"])}" alt="Copertina di {e(libro["titolo"])}" loading="lazy">'
    iniziali = e(libro["titolo"][:1].upper())
    return f'<div class="copertina-vuota" aria-hidden="true"><span>{iniziali}</span></div>'


def scheda_bottone(libro):
    if libro.get("link"):
        return (
            f'<a class="bottone" href="{e(libro["link"])}" target="_blank" rel="noopener" '
            f'data-goatcounter-click="{e(evento("compra", libro["titolo"]))}" '
            f'data-goatcounter-title="Compra: {e(libro["titolo"])}">'
            f'Compra su {e(libro.get("negozio", "Amazon"))}</a>'
        )
    return '<span class="bottone bottone-spento">Presto disponibile</span>'


def scheda(libro):
    autore = AUTORI.get(libro["autore"], {"nome": libro["autore"], "id": ""})
    prezzo = f'<p class="prezzo">{e(libro["prezzo"])}</p>' if libro.get("prezzo") else ""
    if libro.get("link"):
        bottone = (
            f'<a class="bottone" href="{e(libro["link"])}" target="_blank" rel="noopener" '
            f'data-goatcounter-click="{e(evento("compra", libro["titolo"]))}" '
            f'data-goatcounter-title="Compra: {e(libro["titolo"])}">'
            f'Compra su {e(libro.get("negozio", "Amazon"))}</a>'
        )
    else:
        bottone = '<span class="bottone bottone-spento">Presto disponibile</span>'
    lingua = libro.get("lingua", "") or "Italiano"
    estero = lingua.lower() != "italiano"
    badge = f'<p class="lingua">Libro in {e(lingua.lower())}</p>' if estero else ""
    return f"""<article class="libro" id="{evento('libro', libro['titolo'])}" data-genere="{e(libro.get("genere", ""))}" data-estero="{"1" if estero else ""}" data-cerca="{e(" ".join([libro["titolo"], autore["nome"], libro.get("genere", ""), lingua]).lower())}">
  <div class="copertina">{copertina(libro)}</div>
  <div class="libro-testo">
    <p class="genere">{e(libro.get("genere", ""))}<span class="formato">{e(libro.get("formato", ""))}</span></p>
    <h3>{e(libro["titolo"])}</h3>
    {badge}
    <p class="autore">di <a href="autori.html#{e(autore["id"])}">{e(autore["nome"])}</a></p>
    <p class="descrizione">{e(libro.get("descrizione", ""))}</p>
    {prezzo}
    {bottone}
  </div>
</article>"""


def griglia(libri):
    if not libri:
        return '<p class="vuoto">I libri arrivano a breve.</p>'
    return '<div class="griglia">' + "\n".join(scheda(l) for l in libri) + "</div>"


def foto_autore(a):
    if a.get("foto"):
        return f'<img class="foto" src="{e(a["foto"])}" alt="Foto di {e(a["nome"])}">'
    return f'<span class="foto foto-vuota" aria-hidden="true">{e(a["nome"][:1])}</span>'


def elenco_autori():
    righe = []
    for a in DATI["autori"]:
        n = sum(1 for l in LIBRI if l["autore"] == a["id"])
        righe.append(
            f'<a class="autore-carta" href="autori.html#{e(a["id"])}">'
            f'{foto_autore(a)}'
            f'<span><strong>{e(a["nome"])}</strong><br><small>{n} libri sul sito</small></span></a>'
            if n else
            f'<a class="autore-carta" href="autori.html#{e(a["id"])}">'
            f'<span class="foto foto-vuota" aria-hidden="true">{e(a["nome"][:1])}</span>'
            f'<span><strong>{e(a["nome"])}</strong><br><small>Vedi i libri</small></span></a>'
        )
    return "".join(righe)


def home():
    # In home: i primi libri di ogni autore, alternati
    per_autore = [[l for l in LIBRI if l["autore"] == a["id"]] for a in DATI["autori"]]
    ultimi = [l for gruppo in zip(*per_autore) for l in gruppo][:8]
    corpo = f"""<section class="apertura">
  <div class="contenitore">
    <p class="occhiello">Una piccola libreria online</p>
    <h1>{e(SITO["motto"])}</h1>
    <p class="sottotitolo">Sfoglia il catalogo e compra ogni libro direttamente dal negozio del suo autore.</p>
    <a class="bottone bottone-grande" href="catalogo.html">Vedi il catalogo</a>
  </div>
</section>
<section class="contenitore sezione">
  <h2>In vetrina</h2>
  {griglia(ultimi)}
</section>
<section class="contenitore sezione">
  <h2>Gli autori</h2>
  <div class="autori-elenco">{elenco_autori()}</div>
</section>
<section class="contenitore sezione invito">
  <h2>Scrivi anche tu?</h2>
  <p>Se hai pubblicato un ebook e vuoi farlo conoscere, guarda come <a href="pubblica.html">pubblicare con noi</a>. È gratis.</p>
</section>"""
    corpo += blocco_newsletter()
    return pagina("index.html", "Home", corpo)


def catalogo():
    generi = sorted({l.get("genere", "") for l in LIBRI if l.get("genere")})
    filtri = "".join(
        f'<button type="button" data-filtro="{e(g)}">{e(g)}</button>' for g in generi
    )
    # Il filtro compare solo quando c'e' almeno un libro in un'altra lingua.
    if any((l.get("lingua") or "Italiano").lower() != "italiano" for l in LIBRI):
        filtri += '<button type="button" data-filtro="__estero">In altre lingue</button>'

    corpo = f"""<section class="contenitore sezione">
  <h1>Catalogo</h1>
  <div class="cerca">
    <label for="cerca-libro">Cerca un libro o un autore</label>
    <input type="search" id="cerca-libro" placeholder="Scrivi un titolo o un nome" autocomplete="off">
  </div>
  <div class="filtri" role="group" aria-label="Filtra per genere">
    <button type="button" data-filtro="" aria-pressed="true">Tutti</button>{filtri}
  </div>
  <p class="nota" id="cerca-vuoto" hidden>Nessun libro trovato. Prova con un'altra parola o scegli "Tutti".</p>
  {griglia(LIBRI)}
</section>
<script>
(function () {{
  var norm = function (t) {{ return t.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g, ''); }};
  var campo = document.getElementById('cerca-libro');
  var vuoto = document.getElementById('cerca-vuoto');
  var f = '';
  function aggiorna() {{
    var q = norm(campo.value.trim());
    var visti = 0;
    document.querySelectorAll('.libro').forEach(function (l) {{
      var okFiltro = f === '__estero' ? !!l.dataset.estero : (f === '' || l.dataset.genere === f);
      var okTesto = !q || norm(l.dataset.cerca).indexOf(q) !== -1;
      l.hidden = !(okFiltro && okTesto);
      if (!l.hidden) visti++;
    }});
    vuoto.hidden = visti > 0;
  }}
  document.querySelectorAll('.filtri button').forEach(function (b) {{
    b.addEventListener('click', function () {{
      f = b.dataset.filtro;
      document.querySelectorAll('.filtri button').forEach(function (x) {{ x.setAttribute('aria-pressed', x === b); }});
      aggiorna();
    }});
  }});
  campo.addEventListener('input', aggiorna);
}})();
</script>"""
    return pagina("catalogo.html", "Catalogo", corpo, "Tutti gli ebook del sito, divisi per genere.")


def youtube_autori():
    yt = SITO.get("youtube")
    if not yt:
        return ""
    return (f'<p class="sottotitolo">Guarda le presentazioni degli autori sul nostro canale YouTube. '
            f'<a href="{e(yt)}" target="_blank" rel="noopener" data-goatcounter-click="youtube-autori" data-goatcounter-title="YouTube (Autori)">Vai al canale</a></p>')


def autori():
    blocchi = []
    for a in DATI["autori"]:
        suoi = [l for l in LIBRI if l["autore"] == a["id"]]
        foto = (
            f'<img class="foto" src="{e(a["foto"])}" alt="Foto di {e(a["nome"])}">'
            if a.get("foto")
            else f'<div class="foto foto-vuota" aria-hidden="true">{e(a["nome"][:1])}</div>'
        )
        link = (
            f'<p><a class="bottone" href="{e(a["link"])}" target="_blank" rel="noopener" data-goatcounter-click="{e(evento("autore", a["nome"]))}" data-goatcounter-title="Pagina Amazon: {e(a["nome"])}">Tutti i suoi libri su Amazon</a></p>'
            if a.get("link")
            else ""
        )
        altri = "".join(
            f'<a class="bottone bottone-secondario" href="{e(x["url"])}" target="_blank" rel="noopener" data-goatcounter-click="{e(evento("link-autore", a["nome"] + " " + x["testo"]))}">{e(x["testo"])}</a>'
            for x in a.get("altri_link", [])
        )
        if altri:
            link += f'<p class="altri-link">{altri}</p>'
        cerca = " ".join([a["nome"]] + [l["titolo"] for l in suoi]).lower()
        blocchi.append(f"""<section class="autore-blocco" id="{e(a["id"])}" data-cerca="{e(cerca)}">
  <div class="autore-testa">{foto}<div><h2>{e(a["nome"])}</h2>{f"<p>{e(a['bio'])}</p>" if a.get("bio") else ""}{link}</div></div>
  {griglia(suoi)}
</section>""")
    ricerca = """<div class="cerca">
  <label for="cerca-autore">Cerca un autore o un libro</label>
  <input type="search" id="cerca-autore" placeholder="Scrivi un nome o un titolo" autocomplete="off">
  <p class="nota" id="cerca-vuoto" hidden>Nessun autore trovato. Prova con un'altra parola.</p>
</div>"""
    script = """<script>
(function () {
  var norm = function (t) { return t.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g, ''); };
  var campo = document.getElementById('cerca-autore');
  var vuoto = document.getElementById('cerca-vuoto');
  var blocchi = document.querySelectorAll('.autore-blocco');
  campo.addEventListener('input', function () {
    var q = norm(campo.value.trim());
    var visti = 0;
    blocchi.forEach(function (b) {
      var ok = !q || norm(b.dataset.cerca).indexOf(q) !== -1;
      b.hidden = !ok;
      if (ok) visti++;
    });
    vuoto.hidden = visti > 0;
  });
})();
</script>"""
    corpo = f'<div class="contenitore sezione"><h1>Autori</h1>{youtube_autori()}{ricerca}{"".join(blocchi)}</div>{script}'
    return pagina("autori.html", "Autori", corpo, "Gli autori del sito e i loro libri.")


def chi_siamo():
    email = SITO.get("email")
    contatto = (
        f'<p>Scrivici a <a href="mailto:{e(email)}">{e(email)}</a>.</p>'
        if email
        else "<p>L'indirizzo email per i contatti arriva a breve.</p>"
    )
    corpo = f"""<section class="contenitore sezione stretto">
  <h1>Chi siamo</h1>
  <p>{e(SITO["nome"])} è una vetrina di ebook scritti da autori indipendenti. Ogni libro rimanda al negozio del suo autore, che lo vende e lo consegna.</p>
  <h2>Contatti</h2>
  {contatto}
  <h2>Sei un autore?</h2>
  <p>Puoi mostrare gratis i tuoi libri sul sito: trovi tutto nella pagina <a href="pubblica.html">Pubblica con noi</a>.</p>
</section>"""
    return pagina("chi-siamo.html", "Chi siamo", corpo)


def novita():
    nov = DATI.get("novita", {})
    per_titolo = {l["titolo"]: l for l in LIBRI}
    sezioni = []
    # Ultime uscite: gli ultimi libri aggiunti a dati.json, i piu' recenti per primi.
    # I libri con "fuori_novita": true restano solo nel catalogo (es. autori che mandano molti libri insieme).
    uscite = [l for l in reversed(LIBRI) if not l.get("fuori_novita")][: nov.get("uscite_quante", 12)]
    if uscite:
        sezioni.append(f'<section class="contenitore sezione"><h2>Ultime uscite</h2>{griglia(uscite)}</section>')
    cons = nov.get("consiglio", {})
    libro = per_titolo.get(cons.get("titolo", ""))
    if libro:
        sezioni.append(f"""<section class="contenitore sezione">
  <div class="consiglio">
    <div class="copertina">{copertina(libro)}</div>
    <div>
      <p class="occhiello">Il consiglio del mese</p>
      <h2>{e(libro["titolo"])}</h2>
      <p class="autore">di {e(AUTORI[libro["autore"]]["nome"])}</p>
      <p>{e(cons.get("testo") or libro.get("descrizione", ""))}</p>
      {scheda_bottone(libro)}
    </div>
  </div>
</section>""")
    spec = nov.get("speciale", {})
    speciali = [per_titolo[t] for t in spec.get("libri", []) if t in per_titolo]
    if speciali:
        sezioni.append(f'<section class="contenitore sezione"><h2>{e(spec.get("titolo", ""))}</h2>{griglia(speciali)}</section>')
    corpo = f"""<section class="contenitore sezione" style="padding-bottom:0">
  <h1>Novità</h1>
  <p class="sottotitolo">I libri appena usciti, il consiglio del mese e le letture di stagione.</p>
</section>
{"".join(sezioni)}{blocco_newsletter()}"""
    return pagina("novita.html", "Novità", corpo, "Le ultime uscite e il consiglio del mese.")


def altri_modi_email(email, oggetto, en=False):
    """Alternative al pulsante mailto, per chi non ha un programma di posta configurato."""
    from urllib.parse import quote
    gmail = f"https://mail.google.com/mail/?view=cm&fs=1&to={quote(email)}&su={quote(oggetto)}"
    t = ("If the button does nothing, write to" if en else "Se il pulsante non apre la posta, scrivi a")
    g = ("Write with Gmail" if en else "Scrivi con Gmail")
    c = ("Copy address" if en else "Copia l'indirizzo")
    ok = ("Copied!" if en else "Copiato!")
    return f"""<p class="nota">{t} <strong>{e(email)}</strong></p>
  <p class="altri-modi"><a class="bottone bottone-secondario" href="{e(gmail)}" target="_blank" rel="noopener" data-goatcounter-click="scrivi-gmail" data-goatcounter-title="Scrivi con Gmail">{g}</a>
  <button type="button" class="bottone bottone-secondario copia-email" data-email="{e(email)}" data-ok="{e(ok)}">{c}</button></p>
  <script>document.querySelectorAll('.copia-email').forEach(function(b){{b.addEventListener('click',function(){{var t=b.textContent;function fatto(){{b.textContent=b.dataset.ok;setTimeout(function(){{b.textContent=t}},2000)}}if(navigator.clipboard){{navigator.clipboard.writeText(b.dataset.email).then(fatto,function(){{prompt('',b.dataset.email)}})}}else{{prompt('',b.dataset.email)}}}})}});</script>"""


def pubblica():
    email = SITO.get("email", "")
    oggetto = "Proposta libro per " + SITO["nome"]
    mailto = f"mailto:{email}?subject=" + oggetto.replace(" ", "%20")
    corpo = f"""<section class="contenitore sezione stretto">
  <h1>Pubblica con noi</h1>
  <p class="sottotitolo">Hai scritto un libro e lo vendi su Amazon? Possiamo mostrarlo qui, accanto ai nostri. È gratis.</p>
  <h2>Come funziona</h2>
  <ol class="passi">
    <li>Ci scrivi a <a href="{e(mailto)}">{e(email)}</a>.</li>
    <li>Leggiamo la proposta e ti rispondiamo.</li>
    <li>Se il libro va bene per il sito, creiamo la tua pagina autore e la scheda del libro.</li>
    <li>Il pulsante "Compra" porta al tuo negozio: le vendite e i guadagni restano tutti tuoi.</li>
  </ol>
  <h2>Pubblichi all'estero o in un'altra lingua?</h2>
  <p>Va bene lo stesso. Mostriamo anche libri in inglese, spagnolo, tedesco o altre lingue, venduti su Amazon.com, Amazon.de, Amazon.fr o sugli altri negozi Amazon. Sulla scheda scriviamo in che lingua è il libro, e il pulsante "Compra" porta al negozio giusto.</p>
  <h2>Cosa mandarci</h2>
  <ul>
    <li>Il link Amazon (o di un altro negozio) di ogni libro.</li>
    <li>La lingua del libro, se non è l'italiano.</li>
    <li>La copertina in buona qualità.</li>
    <li>Due o tre righe di descrizione per ogni libro.</li>
    <li>Una breve presentazione di te e, se vuoi, una foto o un logo.</li>
  </ul>
  <h2>Le regole</h2>
  <ul>
    <li>Il libro deve essere tuo e già in vendita.</li>
    <li>Scegliamo i libri da mostrare, per tenere il sito adatto a tutti.</li>
    <li>Puoi chiedere di togliere i tuoi libri in qualsiasi momento.</li>
    <li>In cambio ti chiediamo solo di condividere il sito con i tuoi lettori.</li>
  </ul>
  <p><a class="bottone bottone-grande" href="{e(mailto)}">Scrivici la tua proposta</a></p>
  {altri_modi_email(email, oggetto)}
  <p class="nota" lang="en">Not Italian? <a href="publish-in-italy.html">Read this page in English</a>.</p>
</section>"""
    return pagina("pubblica.html", "Pubblica con noi", corpo, "Sei un autore indipendente? Mostra gratis i tuoi libri su questo sito.")


def publish_en():
    email = SITO.get("email", "")
    mailto = f"mailto:{email}?subject=" + ("Book proposal for " + SITO["nome"]).replace(" ", "%20")
    corpo = f"""<section class="contenitore sezione stretto">
  <h1>Show your book to Italian readers</h1>
  <p class="sottotitolo">{e(SITO["nome"])} is a small Italian website for independent authors. If you are an author from another country, we can add your books here for free.</p>
  <h2>Who we are</h2>
  <p>We are independent authors who self-publish on Amazon. We started this site to show our books and the books of other indie writers to readers in Italy. The site is in Italian and so are most of our readers.</p>
  <h2>How it works</h2>
  <ol class="passi">
    <li>You email us at <a href="{e(mailto)}">{e(email)}</a>.</li>
    <li>We read your proposal and reply, in English.</li>
    <li>If the book fits the site, we create your author page and a page for each book, with a short description in Italian.</li>
    <li>The "Compra" (Buy) button links to your own store, for example Amazon.com, Amazon.it or Amazon.de. All sales and royalties stay with you.</li>
  </ol>
  <h2>Which books</h2>
  <ul>
    <li>Books already translated into Italian, or written in Italian.</li>
    <li>Books in English or other languages that can be bought from Italy. We label them clearly, for example "Libro in inglese", and readers can find them under "In altre lingue" in the catalogue.</li>
  </ul>
  <h2>What to send us</h2>
  <ul>
    <li>The store link for each book.</li>
    <li>The language of each book.</li>
    <li>A good quality cover image.</li>
    <li>Two or three lines about each book. English is fine: we write the Italian text for you.</li>
    <li>A short bio and, if you like, a photo or logo.</li>
  </ul>
  <h2>The rules</h2>
  <ul>
    <li>The book must be yours and already on sale.</li>
    <li>We choose which books to show, to keep the site suitable for everyone.</li>
    <li>You can ask us to remove your books at any time.</li>
    <li>It is free. We only ask you to share the site with your readers.</li>
  </ul>
  <p><a class="bottone bottone-grande" href="{e(mailto)}">Send us your book</a></p>
  {altri_modi_email(email, "Book proposal for " + SITO["nome"], en=True)}
  <p class="nota" lang="it">Sei italiano? <a href="pubblica.html">Leggi la pagina in italiano</a>.</p>
</section>"""
    return pagina("publish-in-italy.html", "Publish in Italy", corpo, "Independent author from abroad? Show your books to Italian readers for free.", lingua="en")


def app():
    email = SITO.get("email", "")
    mailto = f"mailto:{email}?subject=" + "Voglio fare il tester di Scaffali di Casa".replace(" ", "%20") + "&body=" + "Ciao, vorrei provare l'app. Il mio indirizzo Gmail è: ".replace(" ", "%20")
    foto = "".join(
        f'<figure><img src="assets/app/{n}.jpg" alt="{e(d)}" loading="lazy"><figcaption>{e(d)}</figcaption></figure>'
        for n, d in [
            ("scaffale", "I libri sugli scaffali"),
            ("copertine", "La vista con le copertine"),
            ("lettore", "Il lettore di ePub e PDF"),
            ("scheda", "La scheda per aggiungere un libro"),
        ]
    )
    corpo = f"""<section class="contenitore sezione stretto">
  <h1>Scaffali di Casa</h1>
  <p class="sottotitolo">La nostra app Android per tenere in ordine i libri di casa. È gratis.</p>
  <ul>
    <li>Metti i libri su scaffali virtuali e guardali come dorsi su una mensola o come copertine.</li>
    <li>Segna a che punto sei: da leggere, in lettura, letto.</li>
    <li>Raggruppa i libri di una serie e tieni il numero di ogni volume.</li>
    <li>Leggi gli ebook in formato ePub o PDF direttamente nell'app.</li>
    <li>Per un libro di carta basta la foto della copertina.</li>
    <li>Fino a tre scaffali, uno per ogni persona di casa, con i nomi che scegli tu.</li>
  </ul>
  <p><a class="bottone bottone-grande" href="app/ScaffaliDiCasa.apk" download data-goatcounter-click="scarica-app" data-goatcounter-title="Download APK Scaffali di Casa">Scarica l'APK (build 5, 1,7 MB)</a></p>
  <p class="nota">Solo per Android. L'app non è ancora sul Play Store, per questo si installa dal file.</p>
</section>
<section class="contenitore sezione">
  <div class="app-foto">{foto}</div>
</section>
<section class="contenitore sezione stretto">
  <h2>Come installarla</h2>
  <ol class="passi">
    <li>Apri questa pagina dal telefono Android e tocca "Scarica l'APK".</li>
    <li>Se il browser avvisa che il file può essere dannoso, tocca "Scarica comunque".</li>
    <li>A download finito, tocca la notifica o apri il file dalla cartella Download.</li>
    <li>Il telefono chiede il permesso di installare app da questa fonte: tocca "Impostazioni", attiva "Consenti da questa fonte" e torna indietro.</li>
    <li>Tocca "Installa". Se compare Play Protect, scegli "Installa comunque".</li>
    <li>Trovi l'app "Scaffali di Casa" tra le altre app del telefono.</li>
  </ol>
  <p class="nota">Le voci possono cambiare un po' da un telefono all'altro. Dopo l'installazione puoi togliere il permesso dalle impostazioni del browser.</p>
  <h2>Diventa tester</h2>
  <p>Vogliamo pubblicare l'app sul Play Store. Per farlo Google chiede che almeno 12 persone la provino per 14 giorni. Se ci aiuti, ti aggiungiamo alla prova e ricevi l'app e i suoi aggiornamenti direttamente dal Play Store.</p>
  <ol class="passi">
    <li>Mandaci il tuo indirizzo Gmail, quello che usi sul telefono.</li>
    <li>Ti rispondiamo con il link per entrare nella prova.</li>
    <li>Installi l'app dal Play Store e la tieni sul telefono per almeno 14 giorni.</li>
  </ol>
  <p><a class="bottone bottone-grande" href="{e(mailto)}" data-goatcounter-click="tester-app" data-goatcounter-title="Richiesta tester">Voglio fare il tester</a></p>
  <p class="nota">Se il pulsante non apre la posta, scrivi a {e(email)} con oggetto "Tester Scaffali di Casa".</p>
</section>"""
    return pagina("app.html", "La nostra app", corpo, "Scaffali di Casa, l'app Android gratis per catalogare i libri di casa e leggere ePub e PDF.")


def privacy_statistiche():
    if SITO.get("goatcounter"):
        return ("<p>Questo sito non usa cookie e non contiene pubblicità. Per contare le visite e i clic sui pulsanti di acquisto "
                "usa <a href=\"https://www.goatcounter.com\" target=\"_blank\" rel=\"noopener\">GoatCounter</a>, "
                "che non usa cookie e non salva dati personali: vediamo solo numeri complessivi, come le pagine più visitate.</p>")
    return "<p>Questo sito non usa cookie, non raccoglie dati personali e non contiene strumenti di statistica o pubblicità.</p>"


def privacy():
    corpo = f"""<section class="contenitore sezione stretto">
  <h1>Privacy</h1>
  {privacy_statistiche()}
  <p>Il sito è ospitato da GitHub Pages, che può registrare dati tecnici delle visite, come l'indirizzo IP, per motivi di sicurezza.</p>
  <p>Se ti iscrivi alla newsletter dal modulo "Avvisami delle novità", la tua email viene salvata su <a href="https://www.mailerlite.com/legal/privacy-policy" target="_blank" rel="noopener">MailerLite</a> e usata solo per mandarti le novità del sito. Il modulo usa Google reCAPTCHA contro lo spam. In fondo a ogni mail c'è il link per cancellarti.</p>
  <p>Quando premi un pulsante di acquisto vai sul sito del negozio (per esempio Amazon), che ha una sua informativa privacy.</p>
  <p>Per domande scrivi dalla pagina <a href="chi-siamo.html">Chi siamo</a>.</p>
</section>"""
    return pagina("privacy.html", "Privacy", corpo)


def privacy_turnipaga():
    # Stesso testo della privacy policy dentro l'app Turni&Paga: se cambia uno, va cambiato anche l'altro.
    corpo = """<section class="contenitore sezione stretto">
  <h1>Privacy policy di Turni&amp;Paga</h1>
  <p>Ultimo aggiornamento: 24 dicembre 2026</p>
  <p>Turni&amp;Paga è un'app di Andybrightwood. Non raccoglie, non vende e non riceve i tuoi dati: non ha account, pubblicità o statistiche e non usa Internet.</p>
  <p>I turni, le note, i cicli, le paghe e le impostazioni che inserisci restano salvati sul tuo telefono.</p>
  <p>Se sul telefono è attivo il backup di Android, una copia dei dati può essere salvata nel tuo account Google, secondo le regole di Google. Puoi disattivarlo dalle impostazioni del telefono.</p>
  <p>Quando tocchi "Condividi", il testo del riepilogo o della richiesta di cambio turno passa all'app che scegli tu. Da quel momento valgono le regole di quell'app.</p>
  <p>Per cancellare i dati, disinstalla l'app oppure usa "Cancella dati" nelle impostazioni di Android. L'eventuale copia di backup si elimina dal tuo account Google.</p>
  <p>Per domande: <a href="mailto:andybrightwood.app@gmail.com?subject=Privacy%20Turni%26Paga">andybrightwood.app@gmail.com</a></p>
</section>"""
    return pagina("privacy-turnipaga.html", "Privacy policy di Turni&Paga", corpo,
                  "Come l'app Android Turni&Paga tratta i dati: restano sul telefono.")


def main():
    for nome, fn in [
        ("index.html", home),
        ("catalogo.html", catalogo),
        ("autori.html", autori),
        ("chi-siamo.html", chi_siamo),
        ("privacy.html", privacy),
        ("privacy-turnipaga.html", privacy_turnipaga),
        ("pubblica.html", pubblica),
        ("novita.html", novita),
        ("app.html", app),
        ("publish-in-italy.html", publish_en),
    ]:
        (ROOT / nome).write_text(fn(), encoding="utf-8")
    # Il file CNAME collega il dominio: si attiva solo dopo aver impostato i DNS su Hostinger.
    if SITO.get("dominio_attivo"):
        (ROOT / "CNAME").write_text(SITO["dominio"] + "\n", encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    print("Pagine generate.")


if __name__ == "__main__":
    main()
