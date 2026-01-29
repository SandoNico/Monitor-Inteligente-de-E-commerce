import requests
from bs4 import BeautifulSoup
import sqlite3
from datetime import datetime
from textblob import TextBlob 

# !función para calcular los sentimientos de los clientes
def calcular_sentimiento(texto):
    if not texto:
        return 0.0
    analisis = TextBlob(texto)
    return analisis.sentiment.polarity 

# !función para registrar datos
def registrar_datos(nombre, categoria, precio, url, sentimiento):
    conn = sqlite3.connect('market_monitor.db')
    cursor = conn.cursor()

    cursor.execute('''
        INSERT OR IGNORE INTO productos (nombre, categoria, url) VALUES (?, ?, ?) 
    ''', (nombre, categoria, url))
    
    cursor.execute('SELECT id FROM productos WHERE nombre = ?', (nombre,))
    resultado = cursor.fetchone()
    
    if resultado:
        id_producto = resultado[0]
        cursor.execute('''
            INSERT INTO historia_precios (id_producto, precio, sentimiento) 
            VALUES (?,?,?)
        ''', (id_producto, precio, sentimiento))
    
    conn.commit()
    conn.close()
    
# !función para ver en mercado libre
def scrapear_mercadolibre(url, categoria):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        nombre = soup.find("h1", class_="ui-pdp-title").text.strip()
        
        precio_tag = soup.find("span", class_="andes-money-amount__fraction")
        precio = float(precio_tag.text.replace('.','').strip())
        
        revisiones = soup.find_all("p", class_="ui-review-capability-comments__comment_content")
        
        revision_textos = [r.text.strip() for r in revisiones]
        all_text = " ".join(revision_textos)
        
        if not all_text:
            all_text = nombre
            
        sentimiento = TextBlob(all_text).sentiment.polarity
        
        registrar_datos(nombre, categoria, precio, url, sentimiento)
        
        print(f"Éxito: {nombre} | Precio: ${precio} | sentimiento: {sentimiento:.2f}")
        
    except Exception as e:
        print(f"Error en {url}: {e}")

urls = [
    ("https://www.mercadolibre.com.ar/apple-iphone-17-pro-256-gb-naranja-cosmico-distribuidor-autorizado/p/MLA1055308774?pdp_filters=item_id:MLA1544789459#is_advertising=true&searchVariation=MLA1055308774&backend_model=search-backend&position=3&search_layout=grid&type=pad&tracking_id=95bc3112-946c-4cb6-b72e-b424b11bdf60&ad_domain=VQCATCORE_LST&ad_position=3&ad_click_id=Y2Y3M2Y5ODEtMmJlOC00NzM3LWE2MmYtMGJiZGQyMDQxNWJi", "Celulares"),
    
    ("https://articulo.mercadolibre.com.ar/MLA-2155529616-zapatillas-nike-court-vision-low-para-hombre-hm9862-002-_JM?searchVariation=188793610749#polycard_client=search-desktop&searchVariation=188793610749&search_layout=grid&position=5&type=item&tracking_id=b9cadbe9-52dd-4dfb-bc6e-191b928daf00", "Zapatillas"),
    
    ("https://www.mercadolibre.com.ar/camiseta-local-argentina-24-ip8409-adidas/up/MLAU3167357433#polycard_client=search-desktop&search_layout=grid&position=6&type=product&tracking_id=50c83f25-badf-4c6a-9e1a-15947563f020&wid=MLA2078107448&sid=search", "Ropa")
]

if __name__ == "__main__":
    for url, cat in urls:
        scrapear_mercadolibre(url, cat)