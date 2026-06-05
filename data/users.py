# data/users.py

class User:
    def __init__(self, uid, name):
        self.uid = uid
        self.name = name
        self.purchases = []     # list of product IDs
        self.searches = []      # list of categories searched
        self.cart = []          # list of product IDs
        self.ratings = {}       # {product_id: rating}

    def __repr__(self):
        return f"User({self.uid}, {self.name})"


def get_user_data():
    users = []

    # -------- USER 1 --------
    u1 = User(101, "Rahul")
    u1.purchases = [1, 6]  # iPhone, Headphones
    u1.searches = ["Electronics"]
    u1.cart = [3]  # OnePlus
    u1.ratings = {1: 5, 6: 4}

    # -------- USER 2 --------
    u2 = User(102, "Sneha")
    u2.purchases = [8, 10]  # Shoes, T-shirt
    u2.searches = ["Fashion"]
    u2.cart = [11]  # Jeans
    u2.ratings = {8: 5, 10: 4}

    # -------- USER 3 --------
    u3 = User(103, "Amit")
    u3.purchases = [16, 17]  # Washing machine, fridge
    u3.searches = ["Appliances"]
    u3.cart = [18]  # Microwave
    u3.ratings = {16: 4, 17: 5}

    # -------- USER 4 --------
    u4 = User(104, "Priya")
    u4.purchases = [19]  # Python Book
    u4.searches = ["Books", "Electronics"]
    u4.cart = [20]  # DSA Book
    u4.ratings = {19: 5}

    users.extend([u1, u2, u3, u4])

    return users