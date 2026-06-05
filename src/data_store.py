# src/data_store.py

from data.products import get_product_list
from data.users import get_user_data


class DataStore:
    def __init__(self):
        # HashMaps (Dictionaries)
        self.product_map = {}   # {product_id: Product}
        self.user_map = {}      # {user_id: User}

        # Additional structures
        self.category_map = {}  # {category: [product_ids]}

        self.load_data()

    # ---------------- LOAD DATA ----------------
    def load_data(self):
        products = get_product_list()
        users = get_user_data()

        # Load products into HashMap
        for product in products:
            self.product_map[product.pid] = product

            # Category mapping
            if product.category not in self.category_map:
                self.category_map[product.category] = []
            self.category_map[product.category].append(product.pid)

        # Load users into HashMap
        for user in users:
            self.user_map[user.uid] = user

    # ---------------- GETTERS ----------------
    def get_product(self, pid):
        return self.product_map.get(pid)

    def get_user(self, uid):
        return self.user_map.get(uid)

    def get_products_by_category(self, category):
        product_ids = self.category_map.get(category, [])
        return [self.product_map[pid] for pid in product_ids]

    # ---------------- DEBUG DISPLAY ----------------
    def display_data(self):
        print("\n📦 Product Map:")
        for pid, product in self.product_map.items():
            print(f"{pid} → {product}")

        print("\n👤 User Map:")
        for uid, user in self.user_map.items():
            print(f"{uid} → {user.name}")

        print("\n📂 Category Map:")
        for category, pids in self.category_map.items():
            print(f"{category} → {pids}")