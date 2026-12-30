from helpers import rank_by_sales
from helpers import check_product

items = [("Laptop", 7), ("Smart TV", 3), ("Smartphone", 3), ("Tablet", 6)]
print(rank_by_sales(items))

print(check_product("Laptop", "999.99", "10", "1"))
print(check_product("", "999.99", "10", "1"))
print(check_product("Laptop", "abc", "10", "1"))
print(check_product("Laptop", "5", "2.5", "1"))
print(check_product("Laptop", "5", "-3", "1"))