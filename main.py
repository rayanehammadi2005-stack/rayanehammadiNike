from selenium.webdriver.chrome.webdriver import WebDriver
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

monpilote.get("https://www.nike.com/")

produit = "veste"

try:
    loupe = WebDriverWait(monpilote, 10).until(
        expected_conditions.element_to_be_clickable(
            (By.CSS_SELECTOR, 'button[aria-label="Search"]')
        )
    )
    loupe.click()
    time.sleep(2)
except:
    pass

mazone = WebDriverWait(monpilote, timeout=10).until(
    expected_conditions.element_to_be_clickable(
        (By.XPATH, '//*[@id="gn-search-input"]')
    )
)
mazone.send_keys(produit)
mazone.send_keys(Keys.ENTER)


# //*[@id="skip-to-products"]/div[1]/div/figure/a[1]
# //*[@id="skip-to-products"]/div[2]/div/figure/a[1]
# //*[@id="skip-to-products"]/div[*]/div/figure/a[1]  commentaire

listeProduits = WebDriverWait(monpilote, timeout=3).until(
    expected_conditions.presence_of_all_elements_located(
        (By.XPATH, '//*[@id="skip-to-products"]/div[*]/div/figure/a[1]')
    )
)

listePrix = WebDriverWait(monpilote, timeout=3).until(
    expected_conditions.presence_of_all_elements_located(
        (By.XPATH, '//*[@id="skip-to-products"]/div[*]/div/figure/div/div[2]')
    )
)


a = []
a.append(["Veste"])
for x in listeProduits:
    veste = x.text
    print(veste)
    r = [veste]
    a.append(r)

b = []
b.append(["Prix"])
for x in listePrix:
    prix = x.text
    prix = prix.split("\n")[0]
    prix = prix.split(" ")[0]
    print(prix)
    r = [prix]
    b.append(r)

e = []
for i in range(len(a)):
    x = a[i][0]
    y = b[i][0]
    r = [x, y]
    e.append(r)


print(a)

import csv

fichier = open("Nike RayaneHammadi.csv", "w")
écrivain = csv.writer(fichier, delimiter=",")
écrivain.writerows(e)
fichier.close()

input("pause")


input("Presser une touche pour quitter...")