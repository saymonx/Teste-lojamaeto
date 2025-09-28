import sqlite3

def create_database():
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        sku TEXT PRIMARY KEY,
        title TEXT,
        price TEXT,
        price_pix TEXT,
        installment_value TEXT,
        installment_number TEXT,
        technical_info TEXT
    )
    ''')

    conn.commit()
    conn.close()
    print("Banco de dados criado com sucesso.")

if __name__ == "__main__":
    create_database()
