from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

# Usa Chromium
options = Options()
options.binary_location = "/usr/bin/chromium-browser"

driver = None
try:
    driver = webdriver.Chrome(options=options)
    driver.get("https://example.com")

    # Attendi che la pagina sia caricata
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "h1"))
    )

    # Estrai h1 via CSS selector
    h1 = driver.find_element(By.CSS_SELECTOR, "h1")
    print("H1:", h1.text)

    # Estrai paragrafo via CSS selector
    paragraphs = driver.find_elements(By.CSS_SELECTOR, "p")
    for i, p in enumerate(paragraphs):
        print(f"P{i+1}:", p.text)

finally:
    if driver:
        driver.quit()
    print("\nScript completato con successo")
    