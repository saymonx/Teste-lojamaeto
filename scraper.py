import requests
from bs4 import BeautifulSoup
import sqlite3

def search_products(query):
    url = f"https://www.lojamaeto.com/search?q={query}"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    products = []
    for item in soup.select(".product-item"):
        sku = item.get("data-id") or "N/A"
        title = item.select_one(".product-title").get_text(strip=True) if item.select_one(".product-title") else "N/A"
        price = item.select_one(".product-price").get_text(strip=True) if item.select_one(".product-price") else "N/A"
        price_pix = "N/A"
        installment_value = "N/A"
        installment_number = "N/A"
        technical_info = "N/A"

        products.append({
            "sku": sku,
            "title": title,
            "price": price,
            "price_pix": price_pix,
            "installment_value": installment_value,
            "installment_number": installment_number,
            "technical_info": technical_info,
        })

    return products

def save_to_db(products):
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()

    for p in products:
        cursor.execute('''
        INSERT INTO products (sku, title, price, price_pix, installment_value, installment_number, technical_info)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(sku) DO UPDATE SET
            title=excluded.title,
            price=excluded.price,
            price_pix=excluded.price_pix,
            installment_value=excluded.installment_value,
            installment_number=excluded.installment_number,
            technical_info=excluded.technical_info
        ''', (p["sku"], p["title"], p["price"], p["price_pix"], p["installment_value"], p["installment_number"], p["technical_info"]))

    conn.commit()
    conn.close()
    print("Produtos salvos/atualizados no banco de dados.")

if __name__ == "__main__":
    termo = input("Digite o produto para buscar: ")
    resultados = search_products(termo)
    save_to_db(resultados)
