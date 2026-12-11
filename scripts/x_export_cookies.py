"""Esporta i cookie X dal browser-profile del server (se loggato) — per debug.
Per importare cookie dal tuo PC (dove il login funziona):
  1. Sul tuo PC: apri x.com loggato, F12 > Application > Cookies > https://x.com
     oppure usa l'estensione "Cookie-Editor" > Esporta come JSON
  2. Salva il JSON in /tmp/x_cookies.json sul server e lancia:
     python3 scripts/x_import_cookies.py /tmp/x_cookies.json
"""
import json, pathlib
from playwright.sync_api import sync_playwright
PROFILE="/root/.hermes/profiles/raziel-news/browser-profile"
with sync_playwright() as p:
    ctx=p.chromium.launch_persistent_context(PROFILE, headless=True, channel="chromium", viewport={"width":1280,"height":900}, args=["--no-sandbox","--disable-dev-shm-usage"])
    page=ctx.pages[0] if ctx.pages else ctx.new_page()
    # prova a leggere i cookie via CDP se loggato
    cookies=ctx.cookies()
    print(f"Cookie in profilo: {len(cookies)}")
    for c in cookies[:6]:
        print(f"  {c['name']} domain={c['domain']} exp={c.get('expires',0)}")
    # salva per backup
    pathlib.Path("/tmp/x_cookies_export.json").write_text(json.dumps(cookies, indent=2))
    print("Salvati in /tmp/x_cookies_export.json (se presenti)")
    ctx.close()
