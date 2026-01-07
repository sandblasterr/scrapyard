from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time
import json

# Configurazione Chromium
options = Options()
options.binary_location = "/usr/bin/chromium-browser"

# URL target
URL_MESOLCINA = "https://www.local.ch/it/s/mesolcina?rid=3d780d"

# Selettori pagina business (semplificati dopo debug)
SELECTORS = {
    "nome": "h1",
    "indirizzo": ".tk button span",
    "telefono": "a[href^='tel:']",
    "email": "a[href^='mailto:']",
    "website": ".pp a[target='_blank']",
    "settore": "#page-content > div > div.gd > section:nth-child(6) > section"
}

def estrai_testo(driver, selector):
    """Estrae il testo da un selettore, ritorna stringa vuota se non trovato"""
    try:
        elem = driver.find_element(By.CSS_SELECTOR, selector)
        return elem.text.strip()
    except:
        return ""

def estrai_indirizzo(driver):
    """Estrae l'indirizzo provando diversi selettori"""
    try:
        # Prova diversi selettori per l'indirizzo
        selettori = [
            ".tk button span",
            ".tk span",
            "button[aria-label*='indirizzo'] span",
            "[data-testid='address']"
        ]
        for sel in selettori:
            try:
                elems = driver.find_elements(By.CSS_SELECTOR, sel)
                for elem in elems:
                    text = elem.text.strip()
                    # Verifica che sembri un indirizzo (contiene numero o via/strada)
                    if text and (any(c.isdigit() for c in text) or
                                 any(kw in text.lower() for kw in ["via", "strada", "piazza", "viale"])):
                        return text
            except:
                continue
        return ""
    except:
        return ""

def estrai_telefono(driver):
    """Estrae il numero di telefono"""
    try:
        elem = driver.find_element(By.CSS_SELECTOR, "a[href^='tel:']")
        return elem.text.strip()
    except:
        return ""

def estrai_email(driver):
    """Estrae l'email"""
    try:
        elem = driver.find_element(By.CSS_SELECTOR, "a[href^='mailto:']")
        return elem.text.strip()
    except:
        return ""

def estrai_website(driver):
    """Estrae il sito web dell'azienda dalla sezione contatti"""
    try:
        # Lista di siti aggregatori da escludere
        escludi = [
            "local.ch", "localcities.ch", "search.ch", "facebook.com",
            "instagram.com", "google.com", "renovero.ch", "anbieter-vergleich.ch",
            "digitalone.site", "wa.me", "swisstopo", "localsearch",
            "twitter.com", "linkedin.com", "youtube.com", "tiktok.com",
            "swissmadesoftware.org", "maps.google"
        ]

        # Cerca link solo nella sezione contatti (.pp)
        links = driver.find_elements(By.CSS_SELECTOR, ".pp a[target='_blank']")
        for link in links:
            text = link.text.strip()
            href = link.get_attribute("href") or ""

            # Prendi link con testo che inizia con www. (siti aziendali veri)
            if text.startswith("www."):
                return text

            # Oppure link con href che sembra un sito aziendale
            if href.startswith("http"):
                # Controlla che non sia un sito escluso
                if not any(dom in href.lower() for dom in escludi):
                    # Preferisci restituire il testo se sembra un URL
                    if text and ("." in text) and not text.startswith("http"):
                        return text
                    # Restituisci l'href
                    return href

        return ""
    except:
        return ""

def estrai_settore(driver):
    """Estrae i settori/categorie dai link /categorie/"""
    try:
        links = driver.find_elements(By.CSS_SELECTOR, "a[href*='/categorie/']")
        settori = []
        for link in links:
            text = link.text.strip()
            if text and text not in settori:
                settori.append(text)
        return ", ".join(settori) if settori else ""
    except:
        return ""

driver = None
try:
    driver = webdriver.Chrome(options=options)
    driver.get(URL_MESOLCINA)

    # Attendi caricamento risultati
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div.lY"))
    )
    time.sleep(2)

    # Raccogli tutti i link delle aziende
    links = driver.find_elements(By.CSS_SELECTOR, "div.lY > div > div > a")
    urls = []
    for link in links:
        href = link.get_attribute("href")
        if href and href not in urls:
            urls.append(href)

    print(f"Trovati {len(urls)} link di aziende\n")

    aziende = []

    for i, url in enumerate(urls):
        try:
            print(f"[{i+1}/{len(urls)}] Visitando: {url[:60]}...")
            driver.get(url)

            # Attendi caricamento pagina
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "#page-content"))
            )
            time.sleep(1)

            # Estrai dati
            nome = estrai_testo(driver, SELECTORS["nome"])
            indirizzo = estrai_indirizzo(driver)
            telefono = estrai_telefono(driver)
            email = estrai_email(driver)
            website = estrai_website(driver)
            settore = estrai_settore(driver)

            if nome:
                azienda = {
                    "nome": nome,
                    "indirizzo": indirizzo,
                    "settore": settore,
                    "telefono": telefono,
                    "email": email,
                    "website": website,
                    "source_url": url
                }
                aziende.append(azienda)

                print(f"   Nome: {nome}")
                print(f"   Indirizzo: {indirizzo}")
                print(f"   Settore: {settore[:50]}..." if len(settore) > 50 else f"   Settore: {settore}")
                print(f"   Tel: {telefono} | Email: {email}")
                print(f"   Web: {website}")
                print()
            else:
                print(f"   [SKIP] Nome non trovato\n")

        except Exception as e:
            print(f"   [ERRORE] {e}\n")
            continue

    print(f"\n--- Totale aziende estratte: {len(aziende)} ---")

    # Salva in JSON
    with open("risultati_mesolcina.json", "w", encoding="utf-8") as f:
        json.dump(aziende, f, ensure_ascii=False, indent=2)
    print("Salvato in risultati_mesolcina.json")

finally:
    if driver:
        driver.quit()
    print("\nScript completato")
