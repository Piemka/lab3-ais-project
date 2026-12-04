import sqlite3

class ShopDatabase:
    def __init__(self, db_name=":memory:"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self._create_table()

    def _create_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                price REAL NOT NULL
            )
        ''')
        self.conn.commit()

    # CREATE (Вставка)
    def add_product(self, title, price):
        self.cursor.execute("INSERT INTO products (title, price) VALUES (?, ?)", (title, price))
        self.conn.commit()
        return self.cursor.lastrowid

    # READ (Поиск)
    def get_product(self, product_id):
        self.cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
        return self.cursor.fetchone()

    def search_by_title(self, keyword):
        self.cursor.execute("SELECT * FROM products WHERE title LIKE ?", ('%' + keyword + '%',))
        return self.cursor.fetchall()

    # UPDATE (Обновление)
    def update_price(self, product_id, new_price):
        # ОШИБКА: перепутаны местами параметры в запросе
        self.cursor.execute("UPDATE products SET price = ? WHERE id = ?", (product_id, new_price)) 
        self.conn.commit()
        return self.cursor.rowcount > 0

    # DELETE (Удаление)
    def delete_product(self, product_id):
        self.cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
        self.conn.commit()
        return self.cursor.rowcount > 0

    def close(self):
        self.conn.close()
