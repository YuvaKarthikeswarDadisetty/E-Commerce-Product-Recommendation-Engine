# data/products.py

class Product:
    def __init__(self, pid, name, category, price, rating):
        self.pid = pid
        self.name = name
        self.category = category
        self.price = price
        self.rating = rating

    def __repr__(self):
        return f"{self.name} ({self.category}) - ₹{self.price} | ⭐{self.rating}"


def get_product_list():
    products = [

        # Electronics
        Product(1, "iPhone 14", "Electronics", 80000, 4.8),
        Product(2, "Samsung Galaxy S21", "Electronics", 55000, 4.6),
        Product(3, "OnePlus 11", "Electronics", 50000, 4.5),
        Product(4, "Dell Laptop", "Electronics", 70000, 4.4),
        Product(5, "HP Laptop", "Electronics", 65000, 4.3),
        Product(6, "Boat Headphones", "Electronics", 3000, 4.2),
        Product(7, "Sony Headphones", "Electronics", 7000, 4.6),

        # Fashion
        Product(8, "Nike Shoes", "Fashion", 4000, 4.5),
        Product(9, "Adidas Shoes", "Fashion", 4500, 4.4),
        Product(10, "Puma T-Shirt", "Fashion", 1200, 4.1),
        Product(11, "Levi's Jeans", "Fashion", 2500, 4.3),
        Product(12, "Zara Jacket", "Fashion", 3500, 4.6),

        # Home
        Product(13, "Sofa Set", "Home", 20000, 4.2),
        Product(14, "Dining Table", "Home", 15000, 4.3),
        Product(15, "Bed Mattress", "Home", 8000, 4.1),

        # Appliances
        Product(16, "LG Washing Machine", "Appliances", 25000, 4.5),
        Product(17, "Samsung Refrigerator", "Appliances", 30000, 4.6),
        Product(18, "IFB Microwave", "Appliances", 12000, 4.4),

        # Books
        Product(19, "Python Programming Book", "Books", 500, 4.7),
        Product(20, "DSA Guide Book", "Books", 600, 4.8),
    ]

    return products