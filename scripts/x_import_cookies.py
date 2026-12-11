"""Importa cookie X esportati dal browser locale nel profilo Playwright del server.

Uso: python3 scripts/x_import_cookies.py /tmp/x_cookies.json

Formati accettati:
  - JSON array di {name,value,domain,path} (Cookie-Editor, EditThisCookie)
  - Playwright storageState {cookies:[...]}
"""
import json, sys, pathlib
from playwright.sync_api import sync_playwright
PROFILE="/root/.hermes/profiles/raziel-news/browser-profile"
src=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path("/tmp/x_cookies.json")
data=json.loads(src.read_text())
cookies=data.get("cookies") if isinstance(data, dict) and "cookies" in data else data if isinstance(data, list) else []
# normalizza domain
norm=[]
for c in cookies:
    if not c.get("domain"):
        c["domain"]=".x.com"
    # normalizza sameSite per Playwright: Strict|Lax|None
    ss = c.get("sameSite")
    if ss in (None, "no_restriction", "unspecified"):
        c["sameSite"] = "None"
    elif isinstance(ss, str):
        low = ss.lower()
        if low == "lax": c["sameSite"] = "Lax"
        elif low == "strict": c["sameSite"] = "Strict"
        elif low == "none": c["sameSite"] = "None"
        else: c["sameSite"] = "Lax"
    # playwright vuole domain/path, rimuovi storeId/session
    norm.append({k:c[k] for k in ("name","value","domain","path","expires","httpOnly","secure","sameSite") if k in c and c[k] is not None})
print(f"Importo {len(norm)} cookie da {src}")
with sync_playwright() as p:
    ctx=p.chromium.launch_persistent_context(PROFILE, headless=True, channel="chromium", args=["--no-sandbox","--disable-dev-shm-usage"])
    ctx.add_cookies(norm)
    page=ctx.pages[0] if ctx.pages else ctx.new_page()
    page.goto("https://x.com/home", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(4000)
    ok=page.locator('[data-testid="SideNav_NewTweet_Button"]').count()
    print("LOGIN_OK:", bool(ok), "URL:", page.url)
    if ok:
        print("✓ sessione importata — ora x_publish_web.py può pubblicare senza API")
    else:
        print("Non loggato — verifica il JSON (serve auth_token + ct0 almeno)")
        print("BODY:", page.locator("body").inner_text()[:400].replace("\n","/"))
    ctx.close()
