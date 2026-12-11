#!/root/.hermes/profiles/raziel-news/venvs/xtools/bin/python
"""Immagine del post X = screenshot del titolo dell'articolo (costo zero).

Dal 2026-12-11, per decisione di Kain, i post X degli articoli non portano piu'
un'illustrazione generata: portano la fotografia della testata dell'articolo
cosi' come appare su raziel.news (occhiello del tema, titolo, data, sommario),
renderizzata in locale dal build Hugo con i CSS veri del sito. Niente API,
niente DIEM, e ogni parola dentro l'immagine e' quella dell'articolo.

Uso (dal repo):
  python3 scripts/x_screenshot.py --article content/posts/<nome>.md     --out <png>
  python3 scripts/x_screenshot.py --article content/posts/<nome>.en.md  --out <png>
Opzioni: --tema dark|light (predefinito dark, il Regno spettrale).

Si rilancia da solo con il python del venv xtools (Playwright + Chromium).
Il sito live non serve: Cloudflare sfida i browser headless, quindi si
fotografa il build locale, servito su 127.0.0.1, con ogni richiesta esterna
bloccata. Uscita: PNG 16:9, 1920x1080.
"""
import argparse
import csv
import functools
import http.server
import io
import os
import pathlib
import subprocess
import sys
import tempfile
import threading
import urllib.parse

VENV_PY = "/root/.hermes/profiles/raziel-news/venvs/xtools/bin/python"
RADICE = pathlib.Path(__file__).resolve().parent.parent
LARGO, ALTO = 1920, 1080          # PNG finale 16:9
SCALA = 2                         # deviceScaleFactor: viewport 960x540 logici
MARGINE = 48                      # aria attorno alla testata, in px logici

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    # il python del venv e' un symlink a quello di sistema: si confronta sys.prefix, non realpath
    if os.path.exists(VENV_PY) and sys.prefix != str(pathlib.Path(VENV_PY).parent.parent):
        os.execv(VENV_PY, [VENV_PY, *sys.argv])
    raise


def permalink(articolo: pathlib.Path) -> str:
    """Percorso pubblico dell'articolo, letto da `hugo list all` (lo slug non si ricava dal nome)."""
    out = subprocess.run(["hugo", "list", "all"], cwd=RADICE, capture_output=True, text=True, check=True).stdout
    rel = str(articolo.resolve().relative_to(RADICE))
    for riga in csv.reader(io.StringIO(out)):
        if riga and riga[0] == rel:
            for campo in riga:
                if campo.startswith("http"):
                    return urllib.parse.urlparse(campo).path
    sys.exit(f"ERRORE: {rel} non compare in `hugo list all` (draft? data futura?)")


class Silenzioso(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--article", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tema", choices=["dark", "light"], default="dark")
    a = ap.parse_args()

    articolo = (RADICE / a.article) if not os.path.isabs(a.article) else pathlib.Path(a.article)
    if not articolo.exists():
        sys.exit(f"ERRORE: articolo assente: {articolo}")
    percorso = permalink(articolo)

    build = tempfile.mkdtemp(prefix="x-shot-", dir=os.environ.get("TMPDIR"))
    subprocess.run(["hugo", "--minify", "--quiet", "--baseURL", "http://127.0.0.1/", "-d", build],
                   cwd=RADICE, check=True)
    pagina = pathlib.Path(build) / urllib.parse.unquote(percorso).lstrip("/") / "index.html"
    if not pagina.exists():
        sys.exit(f"ERRORE: il build non contiene {percorso}")

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Silenzioso, directory=build))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"

    with sync_playwright() as p:
        br = p.chromium.launch(args=["--no-sandbox"])
        ctx = br.new_context(viewport={"width": LARGO // SCALA, "height": ALTO // SCALA},
                             device_scale_factor=SCALA, color_scheme=a.tema)
        ctx.add_init_script(f"try{{localStorage.setItem('theme','{a.tema}')}}catch(e){{}};"
                            f"document.documentElement.setAttribute('data-theme','{a.tema}');")
        # tutto cio' che non e' il build locale (font remoti, analytics) resta fuori
        ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
        pg = ctx.new_page()
        pg.goto(base + percorso, wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
        # solo la testata: via barra, nastro delle Leggi, corpo e piede; la testata
        # sta al centro di un riquadro alto quanto la vista, quindi si fotografa la vista
        alto_vista = ALTO // SCALA
        pg.add_style_tag(content=f"""
            html{{scroll-behavior:auto!important}}
            .header, .legge-nastro, .footer, .post-content, .articolo-illustrazione, #toc,
            .articolo > :not(.occhiello):not(.post-title):not(.articolo-meta):not(.articolo-sommario)
              {{display:none!important}}
            .container, .content{{min-height:0!important;margin:0!important;padding:0!important}}
            main.post{{box-sizing:border-box;height:{alto_vista}px;margin:0 auto!important;
              padding:0 {MARGINE}px!important;display:flex!important;flex-direction:column;justify-content:center;overflow:hidden}}
            main.post > :not(.articolo){{display:none!important}}
            .articolo > *:last-child{{margin-bottom:0!important}}
        """)
        pg.wait_for_timeout(200)
        alto = pg.evaluate("() => { const a = document.querySelector('main.post .articolo'); return a ? a.scrollHeight : 0 }")
        if not alto:
            sys.exit("ERRORE: testata non trovata nella pagina (main.post .articolo)")
        if alto > alto_vista - 2 * MARGINE:
            # testata alta (titolo lungo + sommario): si riduce in scala, non si taglia
            pg.add_style_tag(content=f"main.post .articolo{{zoom:{(alto_vista - 2 * MARGINE) / alto:.3f}}}")
            pg.wait_for_timeout(100)
        pg.evaluate("window.scrollTo(0, 0)")
        pg.screenshot(path=a.out)
        br.close()
    srv.shutdown()
    subprocess.run(["rm", "-rf", build])
    print(f"OK {a.out} {LARGO}x{ALTO} tema={a.tema} pagina={percorso}")


if __name__ == "__main__":
    main()
