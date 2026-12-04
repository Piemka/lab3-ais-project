import unittest
from shop_db import ShopDatabase

class TestShopDatabase(unittest.TestCase):
    def setUp(self):
        # Используем :memory: для тестов, чтобы не создавать файлы
        self.db = ShopDatabase(db_name=":memory:")

    def tearDown(self):
        self.db.close()

    def test_insert_and_search(self):
        # Тест вставки и поиска по ID
        prod_id = self.db.add_product("Ноутбук", 50000)
        product = self.db.get_product(prod_id)
        self.assertIsNotNone(product)
        self.assertEqual(product[1], "Ноутбук")
        self.assertEqual(product[2], 50000)

    def test_update(self):
        # Тест обновления цены
        prod_id = self.db.add_product("Мышь", 1000)
        self.assertTrue(self.db.update_price(prod_id, 1200))
        product = self.db.get_product(prod_id)
        self.assertEqual(product[2], 1200)

    def test_delete(self):
        # Тест удаления
        prod_id = self.db.add_product("Клавиатура", 3000)
        self.assertTrue(self.db.delete_product(prod_id))
        self.assertIsNone(self.db.get_product(prod_id))

    def test_search_by_title(self):
        # Тест поиска по названию
        self.db.add_product("Игровой ноутбук", 80000)
        self.db.add_product("Офисный ноутбук", 40000)
        results = self.db.search_by_title("ноутбук")
        self.assertEqual(len(results), 2)

if __name__ == '__main__':
    unittest.main()
