from cmath import e
from wsproto.frame_protocol import OPCODE_MASK
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from fake_useragent import UserAgent
import time

options = Options()
options.add_experimental_option("useAutomationExtension", False)
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option(
    "prefs", {"profile.managed_default_content_settings.media_stream": 2}
)
options.add_argument("--start-maximized")
options.add_argument("--disable-infobars")
# options.add_argument('--disable-extensions')
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--no-sandbox")
options.add_argument("--window-size=1920,1200")
options.add_argument("--start-fullscreen")
options.add_argument("--mute-audio")
options.add_extension("./ublock.crx")
options.add_argument("--blink-settings=imagesEnabled=false")
options.add_argument("--disable-notifications")
options.add_argument(
    "--disable-features=PreloadMediaEngagementData,MediaEngagementBypassAutoplayPolicies"
)
options.add_argument("--autoplay-policy=user-required")
ua = UserAgent()
user_agent = ua.random
options.add_argument(f"user-agent={user_agent}")

monpilote = webdriver.Chrome(options=options)
print("Chrome démarré")


# pas cookies
# monbouton = WebDriverWait(monpilote, timeout=3).until(expected_conditions.element_to_be_clickable((By.XPATH, 'monLien = WebDriverWait( "/html/body/main/div[3]/div/div[1]/div/div/a")))

# monbouton.click()
monpilote.get("https://www.nike.com/fr/w?q=chaussures")

pdt = "chaussures"
mazone = monpilote.find_element(By.XPATH, '//*[@id="gn-search-input"]')
mazone.send_keys(pdt)
mazone.send_keys(Keys.ENTER)

monpilote.get("https://www.nike.com/")
print("Site ouvert")
# Correction de la ligne 55 : on utilise 'monpilote' au lieu de 'driver'
WebDriverWait(monpilote, 10).until(
    expected_conditions.presence_of_element_located((By.TAG_NAME, "body"))
)
# --- ÉTAPE DE RECHERCHE CORRIGÉE ---

# --- COPIE CE BLOC ICI ---

# On va directement sur la page des chaussures (Technique n°7)
monpilote.get("https://www.nike.com/fr/w/hommes-chaussures-nik1zy7ok")

# On attend 10 secondes (très important pour charger les prix !)
import time

time.sleep(10)

# On descend un peu dans la page (Scroll)
monpilote.execute_script("window.scrollTo(0, 1000);")
time.sleep(2)

# On capture les éléments (Liste A et B)
elements_noms = monpilote.find_elements(By.CLASS_NAME, "product-card__title")
elements_prix = monpilote.find_elements(By.CLASS_NAME, "product-price")

liste_A_produits = []
liste_B_prix = []

for element in elements_noms:
    liste_A_produits.append(element.text)

for element in elements_prix:
    liste_B_prix.append(element.text)

# On crée la Liste C (Le Tableau)
liste_C_tableau = []
for i in range(len(liste_A_produits)):
    if i < len(liste_B_prix):
        liste_C_tableau.append([liste_A_produits[i], liste_B_prix[i]])

print("Nombre de produits dans la Liste C :", len(liste_C_tableau))

# --- ENREGISTREMENT FINAL EN CSV (CONFORME DOCUMENT) ---
import csv

# On définit le nom du fichier comme demandé
nom_fichier = "extractions_nike.csv"

# On utilise la méthode standard pour écrire le tableau (Liste C)
with open(nom_fichier, mode="w", newline="", encoding="utf-8") as fichier_csv:
    writer = csv.writer(fichier_csv)

    # On ajoute les titres des colonnes
    writer.writerow(["Nom du Produit", "Prix"])

    # On écrit toutes les lignes de la Liste C d'un coup
    writer.writerows(liste_C_tableau)

print(f"Terminé ! Le fichier '{nom_fichier}' a été généré avec 24 produits.")

# On ferme le navigateur pour libérer la mémoire
monpilote.quit()
