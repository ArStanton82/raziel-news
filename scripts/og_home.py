#!/root/.hermes/profiles/raziel-news/venvs/xtools/bin/python
"""Card di ripiego (og:image di home e pagine informative) = la testata del sito.

Dal 2026-12-11, su richiesta di Kain: la miniatura del link a raziel.news (post
fissato su X) mostrava ancora la card v3 di genera_og.py, nel vecchio aspetto.
Questa card e' la fotografia della parte alta della home com'e' oggi (barra,
nastro delle Leggi, banner con titolo e citazione), tema scuro, 1200x630,
renderizzata in locale dal build Hugo con i CSS veri.

I file stanno FUORI da static/images/og/ (che e' in .gitignore e la CI rigenera)
e sono versionati: static/images/og-home-v5.png e og-home-v5-en.png. Nome
nuovo a ogni cambio d'aspetto, perche' Cloudflare serve gli asset per nome
dalla cache: la prossima versione e' v6, non una sovrascrittura.

Uso (dal repo): python3 scripts/og_home.py [--versione v5]
"""
import argparse
import functools
import http.server
import os
import pathlib
import subprocess
import sys
import tempfile
import threading

VENV_PY = "/root/.hermes/profiles/raziel-news/venvs/xtools/bin/python"
RADICE = pathlib.Path(__file__).resolve().parent.parent
LARGO, ALTO, SCALA = 1200, 630, 2

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    if os.path.exists(VENV_PY) and sys.prefix != str(pathlib.Path(VENV_PY).parent.parent):
        os.execv(VENV_PY, [VENV_PY, *sys.argv])
    raise


class Silenzioso(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):  # noqa: D401
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--versione", default="v5")
    a = ap.parse_args()

    build = tempfile.mkdtemp(prefix="og-home-", dir=os.environ.get("TMPDIR"))
    subprocess.run(["hugo", "--minify", "--quiet", "--baseURL", "http://127.0.0.1/", "-d", build],
                   cwd=RADICE, check=True)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Silenzioso, directory=build))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"

    uscite = []
    with sync_playwright() as p:
        br = p.chromium.launch(args=["--no-sandbox"])
        for lingua, percorso in (("it", "/"), ("en", "/en/")):
            ctx = br.new_context(viewport={"width": LARGO, "height": ALTO}, device_scale_factor=SCALA,
                                 color_scheme="dark", reduced_motion="reduce")
            ctx.add_init_script("try{localStorage.setItem('theme','dark')}catch(e){};"
                                "document.documentElement.setAttribute('data-theme','dark');")
            ctx.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
            pg = ctx.new_page()
            pg.goto(base + percorso, wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            # il nastro e' animato: fermo, cosi' la foto e' deterministica; il banner
            # riempie tutto lo spazio sotto barra e nastro
            pg.add_style_tag(content="""
                *,*::before,*::after{animation:none!important;transition:none!important}
                html{scroll-behavior:auto!important}
                .home-body,.footer{display:none!important}
            """)
            alto_sopra = pg.evaluate("() => document.querySelector('.home-banner').getBoundingClientRect().top")
            pg.add_style_tag(content=f".home-banner{{height:{ALTO - alto_sopra:.0f}px!important;min-height:0!important}}")
            pg.wait_for_timeout(300)
            nome = f"og-home-{a.versione}.png" if lingua == "it" else f"og-home-{a.versione}-en.png"
            out = RADICE / "static" / "images" / nome
            pg.screenshot(path=str(out), clip={"x": 0, "y": 0, "width": LARGO, "height": ALTO}, scale="css")
            uscite.append(out)
            ctx.close()
        br.close()
    srv.shutdown()
    subprocess.run(["rm", "-rf", build])
    for u in uscite:
        print(f"OK {u.relative_to(RADICE)} {LARGO}x{ALTO}")


if __name__ == "__main__":
    main()
