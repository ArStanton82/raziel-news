"""Pubblica una bozza X dal browser web (costo zero: nessuna chiamata all'API).

Uso: python3 scripts/x_publish_web.py <queue_file> <draft_id>
Flusso: apre il composer, scrive il testo, allega l'immagine, pubblica; poi apre il post
e mette il link come prima risposta. Verifica leggendo indietro. Non tocca la coda:
la pubblicazione la registra il chiamante.

Richiede una sessione valida in /root/.hermes/profiles/raziel-news/browser-profile
(la crea scripts/x_login_web.py).
"""
import json
import re
import sys
import time

from playwright.sync_api import sync_playwright

PROFILE = "/root/.hermes/profiles/raziel-news/browser-profile"
SHOT = "/root/.hermes/profiles/raziel-news/cache/scratch"
COMPOSE = '[data-testid="SideNav_NewTweet_Button"], a[href="/compose/post"], a[href="/Ar_Stanton"]'
EDITOR = "[data-testid='tweetTextarea_0'], textarea[aria-label]"
FILE_INPUT = 'input[data-testid="fileInput"]'
POST_BTN = 'button:has-text("Post"), [data-testid="tweetButtonInline"], [data-testid="tweetButton"]'


def type_lines(page, text):
    # X ha 2 textarea con stesso aria-label, il primo è dietro backdrop -> usa placeholder + force
    ed = page.get_by_placeholder("Che c'è di nuovo?")
    if ed.count()==0:
        ed = page.get_by_placeholder("What's happening?")
    if ed.count()==0:
        ed = page.locator(EDITOR)
    target = ed.nth(1) if ed.count()>1 else ed.first
    target.click(force=True)
    page.wait_for_timeout(500)
    for i, line in enumerate(text.split("\n")):
        if i:
            page.keyboard.press("Shift+Enter")
        page.keyboard.insert_text(line)
        page.wait_for_timeout(120)


def click_post(page):
    btn = page.locator(POST_BTN).last
    for _ in range(40):
        if btn.is_enabled():
            break
        page.wait_for_timeout(250)
    btn.click(force=True)


def newest_tweet_id(page):
    """Legge l'id del post piu' recente dal profilo (il composer appena chiuso).
    Il post fissato sta in cima: si prende SEMPRE il piu' alto numericamente
    (gli snowflake sono monotoni), mai il primo incontrato nel DOM."""
    page.goto("https://x.com/Ar_Stanton", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(4000)
    links = page.locator('a[href*="/status/"]')
    ids = []
    for i in range(links.count()):
        href = links.nth(i).get_attribute("href") or ""
        m = re.search(r"/status/(\d+)", href)
        if m:
            ids.append(int(m.group(1)))
    return str(max(ids)) if ids else None


def main():
    queue_file, draft_id = sys.argv[1], sys.argv[2]
    data = json.load(open(queue_file, encoding="utf-8"))
    draft = next((d for d in data["drafts"] if d["id"] == draft_id), None)
    if draft is None:
        print("BOZZA NON TROVATA:", draft_id)
        return 2
    if draft.get("published_tweet_id"):
        print("GIA PUBBLICATA:", draft["published_tweet_id"])
        return 2

    with sync_playwright() as p:
        # Hetzner è flaggato da Cloudflare Bot Fight: serve headed+XVFB
        ctx = p.chromium.launch_persistent_context(
            PROFILE, headless=False, channel="chromium", viewport={"width": 1280, "height": 1000},
            user_agent=("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
                        "Chrome/131.0.0.0 Safari/537.36"),
            args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-blink-features=AutomationControlled"], locale="it-IT")
        page = ctx.pages[0] if ctx.pages else ctx.new_page()

        page.goto("https://x.com/home", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(5000)
        # check login: SideNav oppure link profilo (più robusto del solo SideNav)
        if page.locator(COMPOSE).count() == 0 and "Ar_Stanton" not in page.locator("body").inner_text():
            print("SENZA SESSIONE: rilanciare scripts/x_login_web.py oppure x_import_cookies.py")
            ctx.close()
            return 3

        # 1. composer (via /compose/post per DOM nuovo)
        page.goto("https://x.com/compose/post", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(3000)
        page.locator(EDITOR).first.wait_for(timeout=20000)
        type_lines(page, draft["text"])
        try:
            chars = page.locator(EDITOR).first.input_value()
        except Exception:
            chars = page.locator(EDITOR).first.inner_text()
        print("TESTO INSERITO:", len(chars), "caratteri")

        # 2. immagine
        img = draft.get("image_path")
        if img:
            try:
                page.locator(FILE_INPUT).first.set_input_files(img)
            except Exception:
                # fallback: cerca input type file
                page.locator('input[type="file"]').first.set_input_files(img)
            page.wait_for_timeout(4000)
            print("IMMAGINE ALLEGATA:", img)
            page.wait_for_timeout(4000)
            print("IMMAGINE ALLEGATA:", img)

        # 3. pubblica
        click_post(page)
        page.wait_for_timeout(6000)
        page.screenshot(path=f"{SHOT}/x-post-{draft_id}.png")

        tweet_id = newest_tweet_id(page)
        print("TWEET_ID:", tweet_id)
        if not tweet_id:
            print("POST NON TROVATO SUL PROFILO")
            ctx.close()
            return 1

        # 4. risposta col link
        link = draft.get("reply_link")
        if link:
            page.goto(f"https://x.com/Ar_Stanton/status/{tweet_id}", wait_until="domcontentloaded",
                      timeout=60000)
            page.wait_for_timeout(4000)
            page.locator('[data-testid="tweetTextarea_0"]').first.click()
            page.wait_for_timeout(500)
            page.keyboard.insert_text(link)
            page.wait_for_timeout(800)
            click_post(page)
            page.wait_for_timeout(5000)
            print("RISPOSTA PUBBLICATA")

        # 5. verifica
        page.goto(f"https://x.com/Ar_Stanton/status/{tweet_id}", wait_until="domcontentloaded",
                  timeout=60000)
        page.wait_for_timeout(4000)
        body = page.locator("body").inner_text()
        print("VERIFICA testo presente:", draft["text"].split("\n")[0][:40] in body)
        print("VERIFICA link presente:", bool(link and link in body))
        print("URL:", page.url)
        ctx.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
