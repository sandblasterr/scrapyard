from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time

# Configurazione Chromium
options = Options()
options.binary_location = "/usr/bin/chromium-browser"

# URL di test - una pagina business specifica (con settore visibile)
TEST_URL = "https://www.local.ch/it/d/claro/6702/pittore/infinity-color-INFS4KIQg-hm91bgRongcQ"

driver = None
try:
    driver = webdriver.Chrome(options=options)
    driver.get(TEST_URL)

    # Attendi caricamento pagina
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#page-content"))
    )
    time.sleep(3)

    print("=== DEBUG PAGINA BUSINESS ===\n")
    print(f"URL: {TEST_URL}\n")

    # Prova diversi selettori per il nome
    print("--- NOME ---")
    selettori_nome = [
        "#page-content > div > div.ax.ga > nav > ol > li:nth-child(3) > span > span > span",
        "h1",
        ".gO h1",
        "section.gO p",
        "[data-testid='business-name']"
    ]
    for sel in selettori_nome:
        try:
            elem = driver.find_element(By.CSS_SELECTOR, sel)
            print(f"  {sel}: '{elem.text[:80]}...' " if len(elem.text) > 80 else f"  {sel}: '{elem.text}'")
        except:
            print(f"  {sel}: NON TROVATO")

    # Prova diversi selettori per indirizzo
    print("\n--- INDIRIZZO ---")
    selettori_indirizzo = [
        "#page-content > div > div.gd > section:nth-child(3) > div > div.pp > section > div.tk > div > div > div.tq > button > span",
        "address",
        ".tk button span",
        ".tk span",
        "[data-testid='address']",
        ".pp .tk",
        "section .tk button"
    ]
    for sel in selettori_indirizzo:
        try:
            elems = driver.find_elements(By.CSS_SELECTOR, sel)
            for i, elem in enumerate(elems[:3]):
                print(f"  {sel}[{i}]: '{elem.text}'")
        except:
            print(f"  {sel}: NON TROVATO")

    # Prova diversi selettori per telefono
    print("\n--- TELEFONO ---")
    selettori_tel = [
        "a[href^='tel:']",
        ".pp a[href^='tel:']",
        "ul li a[href^='tel:']"
    ]
    for sel in selettori_tel:
        try:
            elems = driver.find_elements(By.CSS_SELECTOR, sel)
            for i, elem in enumerate(elems):
                print(f"  {sel}[{i}]: '{elem.text}' -> {elem.get_attribute('href')}")
        except:
            print(f"  {sel}: NON TROVATO")

    # Prova diversi selettori per email
    print("\n--- EMAIL ---")
    selettori_email = [
        "a[href^='mailto:']",
        ".pp a[href^='mailto:']"
    ]
    for sel in selettori_email:
        try:
            elems = driver.find_elements(By.CSS_SELECTOR, sel)
            for i, elem in enumerate(elems):
                print(f"  {sel}[{i}]: '{elem.text}' -> {elem.get_attribute('href')}")
        except:
            print(f"  {sel}: NON TROVATO")

    # Prova diversi selettori per website
    print("\n--- WEBSITE ---")
    selettori_web = [
        "a[href^='http']:not([href*='local.ch'])",
        ".pp a[target='_blank']"
    ]
    for sel in selettori_web:
        try:
            elems = driver.find_elements(By.CSS_SELECTOR, sel)
            for i, elem in enumerate(elems[:5]):  # max 5
                href = elem.get_attribute('href')
                if 'local.ch' not in href:
                    print(f"  {sel}[{i}]: '{elem.text}' -> {href}")
        except:
            print(f"  {sel}: NON TROVATO")

    # Prova diversi selettori per settore
    print("\n--- SETTORE ---")
    selettori_settore = [
        "#page-content > div > div.gd > section:nth-child(6) > section",
        ".gd section:nth-child(6)",
        "section h3",
        ".pp section",
        "[class*='categor']",
        "[class*='rubri']"
    ]
    for sel in selettori_settore:
        try:
            elems = driver.find_elements(By.CSS_SELECTOR, sel)
            for i, elem in enumerate(elems[:3]):
                text = elem.text[:100] if len(elem.text) > 100 else elem.text
                print(f"  {sel}[{i}]: '{text}'")
        except:
            print(f"  {sel}: NON TROVATO")

    # Cerca tutti i link nella sezione contatti che potrebbero essere categorie
    print("\n--- CATEGORIE/RUBRICHE ---")
    try:
        # Cerca link che contengono categorie
        cat_links = driver.find_elements(By.CSS_SELECTOR, "a[href*='/c/']")
        for i, link in enumerate(cat_links[:10]):
            print(f"  /c/ link[{i}]: '{link.text}' -> {link.get_attribute('href')}")
    except:
        print("  Nessuna categoria trovata")

    # Cerca rubriche
    print("\n--- CERCA RUBRICHE (tutti i link) ---")
    try:
        all_links = driver.find_elements(By.CSS_SELECTOR, "a")
        for link in all_links:
            href = link.get_attribute('href') or ""
            text = link.text.strip()
            if "rubri" in href.lower() or "catego" in href.lower() or "pittore" in href.lower() or "impresa" in href.lower():
                print(f"  '{text}' -> {href}")
    except:
        pass

    # Cerca nel breadcrumb
    print("\n--- BREADCRUMB ---")
    try:
        breadcrumb = driver.find_elements(By.CSS_SELECTOR, "nav ol li")
        for i, li in enumerate(breadcrumb):
            print(f"  [{i}]: '{li.text}'")
    except:
        pass

    # Cerca sezione rubriche
    print("\n--- SEZIONE RUBRICHE (testo 'Rubriche') ---")
    try:
        elems = driver.find_elements(By.XPATH, "//*[contains(text(), 'Rubriche') or contains(text(), 'Pittore') or contains(text(), 'Impresa')]")
        for i, elem in enumerate(elems[:10]):
            print(f"  [{i}]: tag={elem.tag_name}, text='{elem.text[:80] if len(elem.text) > 80 else elem.text}'")
    except:
        pass

finally:
    if driver:
        driver.quit()
    print("\n=== FINE DEBUG ===")
