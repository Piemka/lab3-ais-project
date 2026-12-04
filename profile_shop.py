import cProfile
import pstats
import io
from shop_db import ShopDatabase

def run_heavy_operations():
    db = ShopDatabase(db_name=":memory:")
    # Вставляем 10 000 записей для создания нагрузки
    for i in range(10000):
        db.add_product(f"Товар {i}", 1000)
    
    # Много поисков
    for i in range(1000):
        db.search_by_title("Товар 500")
    
    db.close()

if __name__ == '__main__':
    pr = cProfile.Profile()
    pr.enable()
    run_heavy_operations()
    pr.disable()
    s = io.StringIO()
    sortby = 'cumulative'
    ps = pstats.Stats(pr, stream=s).sort_stats(sortby)
    ps.print_stats()
    print(s.getvalue())
