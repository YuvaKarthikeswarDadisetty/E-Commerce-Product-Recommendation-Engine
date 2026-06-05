# main.py

from data.products import get_product_list


def main():
    print("🚀 E-Commerce Recommendation Engine Started\n")

    products = get_product_list()

    print("📦 Available Products:\n")
    for product in products:
        print(product)


if __name__ == "__main__":
    main()