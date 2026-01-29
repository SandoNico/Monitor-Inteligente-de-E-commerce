import sqlite3

def setup_database():
    conn = sqlite3.connect('market_monitor.db')
    cursor = conn.cursor()
    
    # !Tabla de productos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT UNIQUE,
            categoria TEXT,
            url TEXT
        )
    ''')
    
    # !Tabla de precios
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS historia_precios(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_producto INTEGER,
            precio REAL,
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            sentimiento REAL,
            FOREIGN KEY (id_producto) REFERENCES productos (id)
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Base de datos configurada")
    
if __name__ == '__main__':
    setup_database()