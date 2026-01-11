import requests
from bs4 import BeautifulSoup

# URL de la page Jumia à scraper (par exemple, smartphones)
url = "https://www.jumia.sn/smartphones/"

# Télécharger la page HTML
response = requests.get(url)
if response.status_code == 200:
    soup = BeautifulSoup(response.content, "html.parser")
    print("Page téléchargée avec succès !")
else:
    print(f"Erreur lors du téléchargement : {response.status_code}")
    
    
# Trouver les conteneurs de produits
products = soup.find_all("article", class_="prd _fb col c-prd")

# Parcourir chaque produit pour extraire les informations
for product in products[:5]:  # Limité aux 5 premiers produits pour tester
    name = product.find("h3", class_="name").text.strip()
    price = product.find("div", class_="prc").text.strip()
    rating = product.find("div", class_="stars")  # Vérification pour les avis
    
    rating_text = rating.text.strip() if rating else "Pas d'avis"
    
    print(f"Nom : {name}")
    print(f"Prix : {price}")
    print(f"Avis : {rating_text}")
    print("-" * 30)
    
    
import pandas as pd

# Liste pour stocker les données
data = []

# Extraire les données et les stocker dans une liste
for product in products:
    name = product.find("h3", class_="name").text.strip()
    price = product.find("div", class_="prc").text.strip()
    rating = product.find("div", class_="stars")
    rating_text = rating.text.strip() if rating else "Pas d'avis"
    
    data.append({"Nom": name, "Prix": price, "Avis": rating_text})

# Créer un DataFrame
df = pd.DataFrame(data)

# Sauvegarder dans un fichier CSV
df.to_csv("jumia_products.csv", index=False, encoding="utf-8")
print("Les données ont été sauvegardées dans 'jumia_products.csv'")

def get_products(url):
    """Télécharge la page et retourne la liste des produits."""
    response = requests.get(url)
    if response.status_code != 200:
        print(f"Erreur : {response.status_code}")
        return []
    
    soup = BeautifulSoup(response.content, "html.parser")
    products = soup.find_all("article", class_="prd _fb col c-prd")
    return products


def extract_product_data(products):
    """Extrait les informations des produits et les retourne sous forme de liste."""
    data = []
    for product in products:
        name = product.find("h3", class_="name").text.strip()
        price = product.find("div", class_="prc").text.strip()
        rating = product.find("div", class_="stars")
        rating_text = rating.text.strip() if rating else "Pas d'avis"
        data.append({"Nom": name, "Prix": price, "Avis": rating_text})
    return data


def save_to_csv(data, filename):
    """Sauvegarde les données dans un fichier CSV."""
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False, encoding="utf-8")
    print(f"Les données ont été sauvegardées dans '{filename}'")
    
url = "https://www.jumia.sn/smartphones/"
products = get_products(url)
data = extract_product_data(products)
save_to_csv(data, "jumia_products.csv")

def scrape_multiple_pages(base_url, num_pages):
    """Scrape plusieurs pages Jumia et retourne les données."""
    all_data = []
    for page in range(1, num_pages + 1):
        print(f"Scraping page {page}...")
        url = f"{base_url}?page={page}"
        products = get_products(url)
        data = extract_product_data(products)
        all_data.extend(data)
    return all_data

base_url = "https://www.jumia.sn/smartphones/"
all_data = scrape_multiple_pages(base_url, 3)  # Scrape les 3 premières pages
save_to_csv(all_data, "jumia_all_products.csv")