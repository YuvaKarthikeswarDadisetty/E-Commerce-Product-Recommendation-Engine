# main.py

from src.data_store import DataStore


def main():
    print("🚀 E-Commerce Recommendation Engine Started\n")

    # Initialize Data Store
    store = DataStore()

    # Display stored data
    store.display_data()

    # ---------------- TEST LOOKUPS ----------------
    print("\n🔍 Testing Fast Lookup:\n")

    product = store.get_product(1)
    print(f"Product ID 1 → {product}")

    user = store.get_user(101)
    print(f"User ID 101 → {user.name}")

    print("\n📂 Electronics Products:")
    electronics = store.get_products_by_category("Electronics")
    for p in electronics:
        print(p)


if __name__ == "__main__":
    main()