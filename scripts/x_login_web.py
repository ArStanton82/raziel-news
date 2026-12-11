"""Login una tantum a x.com dentro il profilo Playwright persistente — JF aware.

Uso: python3 scripts/x_login_web.py --vault [username]
     python3 scripts/x_login_web.py <username> <password>

Con --vault legge identificativo e password dall'item di login del vault con origin https://x.com
(il valore non passa dalla chat). Salva i cookie in browser-profile/: i giri successivi non
hanno bisogno di credenziali.

Gestisce sia il flusso JF (x.com/i/jf/onboarding) che quello legacy (i/flow/login),
rilevando i blocchi datacenter di X ("Per il momento non puoi accedere",
"Qualcosa è andato storto") e il challenge telefono.
"""
import json
import pathlib
import sys
import time

from playwright.sync_api import sync_playwright

PROFILE = "/root/.hermes/profiles/raziel-news/browser-profile"
VAULT = "/root/.hermes/profiles/raziel-news/vault"
SHOT = "/root/.hermes/profiles/raziel-news/cache/scratch"

USER_SEL = '#jf-input-username_or_email, input[name="username_or_email"], input[name="text"]'
PWD_SEL = 'input[name="password"]'


def creds_from_vault(user=None):
    """Legge l'item di login con origin https://x.com decifrando il vault del profilo."""
    from cryptography.fernet import Fernet

    base = pathlib.Path(VAULT)
    blob = (base / "vault.json.enc").read_bytes()
    key = (base / "vault.key").read_bytes().strip()
    items = json.loads(Fernet(key).decrypt(blob).decode("utf-8")).get("items", [])
    for it in items:
        if it.get("kind") == "login" and (it.get("origin") or "") == "https://x.com":
            return (user or it.get("identifier") or "").lstrip("@"), (it.get("secret") or {}).get("password", "")
    raise SystemExit("nessun item di login con origin https://x.com nel vault")


def _scrivi(campo, valore):
    """Click + digitazione reale: il fill di Playwright non sempre sveglia lo stato React di X."""
    campo.click(force=True)
    campo.fill("", force=True)
    campo.type(valore, delay=60)


def _trova_campo_username(page):
    """Ritorna il campo username visibile (JF o legacy)."""
    for sel in ('#jf-input-username_or_email', 'input[name="username_or_email"]', 'input[name="text"]'):
        loc = page.locator(sel)
        if loc.count():
            for i in range(loc.count()):
                try:
                    if loc.nth(i).is_visible():
                        return loc.nth(i)
                except Exception:
                    continue
    # fallback: ultimo visibile di USER_SEL
    locs = page.locator(USER_SEL)
    for i in range(locs.count()):
        try:
            if locs.nth(i).is_visible():
                return locs.nth(i)
        except Exception:
            continue
    return locs.last


def _campo_password_visibile(page):
    """Password field non-inert e visibile (JF lo tiene inert finché non passi lo step user)."""
    locs = page.locator(PWD_SEL)
    for i in range(locs.count()):
        loc = locs.nth(i)
        try:
            info = loc.evaluate("e => ({inert: !!e.closest('[inert]'), w: e.getBoundingClientRect().width})")
            if not info["inert"] and info["w"] > 0 and loc.is_visible():
                return loc
        except Exception:
            continue
    return None


def _clicca_continua(page):
    """Clicca l'ultimo bottone 'Continua' visibile (JF ha 2, uno hidden)."""
    btns = page.locator('button:has-text("Continua")')
    for i in range(btns.count() - 1, -1, -1):
        try:
            if btns.nth(i).is_visible():
                btns.nth(i).click(force=True)
                return True
        except Exception:
            continue
    # fallback Next
    for sel in ('[data-testid="ocfEnterTextNextButton"]', '[role="button"]:has-text("Continua")'):
        loc = page.locator(sel)
        if loc.count() and loc.first.is_visible():
            loc.first.click(force=True)
            return True
    page.keyboard.press("Enter")
    return True


def _rilevato_blocco(body: str) -> str | None:
    low = body.lower()
    if "per il momento non puoi accedere" in low:
        return "rate-limit datacenter (Per il momento non puoi accedere)"
    if "qualcosa è andato storto" in low:
        return "errore transitorio X (Qualcosa è andato storto)"
    if "telefono" in low and "invieremo un codice" in low:
        return "challenge telefono"
    return None


def main():
    args = sys.argv[1:]
    if args and args[0] == "--vault":
        user, pwd = creds_from_vault(args[1] if len(args) > 1 else None)
    elif len(args) >= 2:
        user, pwd = args[0], args[1]
    else:
        print("Uso: python3 scripts/x_login_web.py --vault [username]")
        return 2

    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            PROFILE, headless=True, channel="chromium", viewport={"width": 1280, "height": 900},
            user_agent=("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                        "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"),
            args=["--no-sandbox", "--disable-dev-shm-usage",
                  "--disable-blink-features=AutomationControlled"],
            locale="it-IT")
        # stealth base
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.add_init_script("Object.defineProperty(navigator,'webdriver',{get:()=>undefined});"
                             "window.chrome={runtime:{}};")
        # evita il preflight passkey che sporca i log
        try:
            page.route("**/passkey_one_fa", lambda r: r.abort())
        except Exception:
            pass

        print(f"→ apro x.com/i/flow/login come {user}")
        page.goto("https://x.com/i/flow/login", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(4000)

        # attende il campo username (JF o legacy)
        try:
            page.wait_for_selector(USER_SEL, timeout=30000)
        except Exception:
            print("TIMEOUT attesa campo username — URL:", page.url)
            print("BODY:", page.locator("body").inner_text()[:500].replace("\n", " / "))
            page.screenshot(path=f"{SHOT}/x-login-fail.png")
            ctx.close()
            return 1

        campo = _trova_campo_username(page)
        _scrivi(campo, user)
        page.wait_for_timeout(700)
        print("username inserito:", campo.input_value()[:20])
        page.screenshot(path=f"{SHOT}/x-login-typed.png")

        _clicca_continua(page)
        page.wait_for_timeout(7000)

        body = page.locator("body").inner_text()
        blocco = _rilevato_blocco(body)
        if blocco:
            print(f"BLOCCO X: {blocco}")
            print("BODY:", body[:500].replace("\n", " / "))
            print("URL:", page.url)
            page.screenshot(path=f"{SHOT}/x-login-fail.png")
            if "rate-limit" in blocco:
                print("\n→ IP datacenter flaggato da X (Hetzner). Soluzioni:")
                print("  1) Ricarica l'API su console.x.com (20$ ≈ 1 mese) e pubblica via API — immediato.")
                print("  2) Esporta i cookie dal browser di Kain (dove il login funziona) con:")
                print("     python3 scripts/x_export_cookies.py  (vedi sotto)")
                print("  3) Usa un proxy residenziale per Playwright.")
                print("  Il profilo browser-profile resta valido: non cancellarlo, riprova tra 12-24h.")
            elif "telefono" in blocco:
                print("CHIEDE IL TELEFONO — serve verifica SMS (non automatizzabile)")
            ctx.close()
            return 4

        # Se non bloccato, dovrebbe esserci il campo password visibile
        pwd_campo = _campo_password_visibile(page)
        # JF a volte ha bisogno di un secondo click su Continua (prima mostra errore transitorio)
        if not pwd_campo:
            body2 = page.locator("body").inner_text()
            if "andato storto" in body2.lower() or "riprova" in body2.lower():
                print("retry dopo errore transitorio…")
                page.wait_for_timeout(2000)
                _clicca_continua(page)
                page.wait_for_timeout(7000)
                pwd_campo = _campo_password_visibile(page)

        if not pwd_campo:
            print("PASSWORD non visibile — URL:", page.url)
            print("BODY:", page.locator("body").inner_text()[:600].replace("\n", " / "))
            page.screenshot(path=f"{SHOT}/x-login-fail.png")
            ctx.close()
            return 1

        print("campo password trovato, inserisco…")
        _scrivi(pwd_campo, pwd)
        # bottone Accedi
        accedi = page.locator('button:has-text("Accedi"), [data-testid="LoginForm_Login_Button"]')
        cliccato = False
        for i in range(accedi.count()-1, -1, -1):
            if accedi.nth(i).is_visible():
                accedi.nth(i).click(force=True)
                cliccato = True
                break
        if not cliccato:
            _clicca_continua(page)
        page.wait_for_timeout(9000)

        print("URL:", page.url)
        ok = page.locator('[data-testid="SideNav_NewTweet_Button"]').count()
        print("LOGIN_OK:", bool(ok))
        if not ok:
            print("TESTO:", page.locator("body").inner_text()[:600].replace("\n", " / "))
            page.screenshot(path=f"{SHOT}/x-login-fail.png")
        else:
            print("✓ sessione salvata in browser-profile/")
        ctx.close()
        return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
