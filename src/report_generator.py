# src/report_generator.py

import os
from datetime import datetime


class ReportGenerator:
    def __init__(self, recommender):
        self.recommender = recommender

    def generate_report(self, user_id):
        user = self.recommender.store.get_user(user_id)

        # Create outputs directory if not exists
        os.makedirs("outputs", exist_ok=True)

        filename = f"outputs/user_{user_id}_report.txt"

        with open(filename, "w", encoding="utf-8") as file:

            # Header
            file.write("E-COMMERCE RECOMMENDATION REPORT\n")
            file.write("=" * 50 + "\n")
            file.write(f"User: {user.name}\n")
            file.write(f"User ID: {user.uid}\n")
            file.write(f"Generated On: {datetime.now()}\n\n")

            # ---------------- TOP PRODUCTS ----------------
            file.write("TOP RECOMMENDED PRODUCTS\n")
            file.write("-" * 50 + "\n")

            top_products = self.recommender.get_top_n_recommendations(user_id, 5)

            for i, (score, pid, product) in enumerate(top_products, 1):
                file.write(f"{i}. {product.name} | {product.category} | Score: {score:.2f}\n")

            # ---------------- CATEGORY ----------------
            file.write("\nRECOMMENDED CATEGORIES\n")
            file.write("-" * 50 + "\n")

            categories = self.recommender.get_category_recommendations(user_id)

            for cat, score in categories[:3]:
                file.write(f"{cat} (Interest Score: {score})\n")

            # ---------------- SIMILAR PRODUCTS ----------------
            file.write("\nSIMILAR PRODUCTS\n")
            file.write("-" * 50 + "\n")

            if top_products:
                first_product = top_products[0][2]
                similar = self.recommender.get_similar_products(first_product.pid)

                for i, (score, pid, product) in enumerate(similar, 1):
                    file.write(f"{i}. {product.name} | {product.category} | Similarity: {score:.2f}\n")

        return filename