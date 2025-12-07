
import os
import pandas as pd
import requests
from bs4 import BeautifulSoup

from models.base import data_dir

URL_PRODUTOS = "https://pedrovncs.github.io/lindosprecos/produtos.html"
PRODUTOS_CSV = os.path.join(data_dir, "produtos.csv")


def baixar_produtos():

    try:
        print("[INFO] Iniciando scraping dos cards de produtos...")

        
        response = requests.get(URL_PRODUTOS, timeout=10)
        response.raise_for_status()  

        
        soup = BeautifulSoup(response.text, "html.parser")

        
        cards = soup.find_all("div", class_="product-card")
        if not cards:
            raise ValueError("Nenhum card de produto encontrado no HTML.")

        produtos = []

        for card in cards:
            
            title_tag = card.find("h5", class_="card-title")
            
            price_tag = card.find("p", class_="card-price")
            
            qtd_tag = card.find("p", attrs={"data-qtd": True})

            
            if not (title_tag and price_tag and qtd_tag):
                continue

            nome = title_tag.get_text(strip=True)

            
            preco_raw = price_tag.get("data-preco", price_tag.get_text(strip=True))

            preco_str = (
                preco_raw.replace("R$", "")
                         .replace("\xa0", "")  
                         .replace(".", "")      
                         .replace(",", ".")    
                         .strip()
            )
            preco = float(preco_str)

            quantidade = int(qtd_tag.get("data-qtd"))

            produtos.append({
                "nome": nome,
                "quantidade": quantidade,
                "preco": preco,
            })

        if not produtos:
            raise ValueError("Nenhum produto válido foi extraído do HTML.")

        os.makedirs(data_dir, exist_ok=True)
        df = pd.DataFrame(produtos)
        df.to_csv(PRODUTOS_CSV, index=False)

        print(f"[OK] {len(df)} produtos salvos em '{PRODUTOS_CSV}'.")

    except Exception as e:
        print(f"[ERRO] Falha no scraping dos produtos: {e}")
