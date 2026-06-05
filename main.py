# main.py

from data.products import get_product_list
from data.users import get_user_data


def main():
    print("🚀 E-Commerce Recommendation Engine Started\n")

    products = get_product_list()
    users = get_user_data()

    # ---------------- DISPLAY PRODUCTS ----------------
    print("📦 Available Products:\n")
    for product in products:
        print(product)

    # ---------------- DISPLAY USERS ----------------
    print("\n👤 User Data:\n")
    for user in users:
        print(f"User ID: {user.uid} | Name: {user.name}")
        print(f"  Purchases: {user.purchases}")
        print(f"  Searches: {user.searches}")
        print(f"  Cart: {user.cart}")
        print(f"  Ratings: {user.ratings}")
        print("-" * 40)


if __name__ == "__main__":
    main()