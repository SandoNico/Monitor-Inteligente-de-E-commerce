# Monitor inteligente de E-commerce

### En db_setup.py
se realiza la conexión con la base de datos SQLite para poder crear si es
que no existe dos tablas de productos y el historial de los precios,
realizando los cambios y cerrando la base de datos cuando sea requerido.

### En scraper.py
importo las librerías:
--requests: para ir a la dirección de la web o url para traer el contenido de la página.
--BeautifulSoap: para convertir el código HTML en código que Python entienda.
--TextBlob: para ver los comentarios positivos y negativos

# En la función calcular_sentimiento()
quiero que retorne 0.0 si no hay comentarios, un comentario neutral
y que devuelva el puntaje de -1 a 1 para ver si los comentarios son positivos
o negativos

# En la funciónn para registrar datos
pongo todas las columnas de la base da datos que creé en SQLite, me conecto con la misma,
guardo un producto, y si ya esxiste lo ignora para no duplicar.
Guardo el precio y el sentimiento vinculándola al id del producto
y guardo los cambios

# En la función scrapear_mercadolibre()
header, es para evitar que me bloqueen por ser un bot...
response.raise_for_status() es por si la página no carga que salte un error, se detenga
y avise.
nombre = soup.find("h1", class_="ui-pdp-title").text.strip() es para que busque el título
de la página.
precio = float(precio_tag.text.replace('.','').strip()) es para buscar los precios
y quitarle los puntos para convertilo en decimal y poder más tarde trabajar con power bi.

revisiones = soup.find_all("p", class_="ui-review-capability-comments__comment_content") es para
recolectar todos los comentarios de los clientes que hay en la página

y con la condición o condicional IF es para que si no hay comentarios, analizar el nombre del
producto para que el valor no sea nulo.

copio y pego las URLs de mercado libre y lo designo a una categoría 

# Visualización del trabajo en Power BI
![Dashboard del trabajo](mercado_libre.jpeg)