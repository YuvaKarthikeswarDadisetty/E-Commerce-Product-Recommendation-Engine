# src/recommender.py

import heapq


class Recommender:
    def __init__(self, data_store):
        self.store = data_store

    # ---------------- SIMILARITY SCORE ----------------
    def calculate_score(self, user, product):
        score = 0

        # Category match with purchased items
        for pid in user.purchases:
            purchased_product = self.store.get_product(pid)
            if purchased_product and purchased_product.category == product.category:
                score += 5

        # Search match
        if product.category in user.searches:
            score += 3

        # Cart relevance
        for pid in user.cart:
            cart_product = self.store.get_product(pid)
            if cart_product and cart_product.category == product.category:
                score += 4

        # Rating influence
        score += product.rating

        return score

    # ---------------- TOP-N USING HEAP ----------------
    def get_top_n_recommendations(self, user_id, n=5):
        user = self.store.get_user(user_id)

        heap = []

        for pid, product in self.store.product_map.items():

            if pid in user.purchases:
                continue

            score = self.calculate_score(user, product)

            # ✅ FIX: add pid as tie-breaker
            heapq.heappush(heap, (score, pid, product))

            if len(heap) > n:
                heapq.heappop(heap)

        return sorted(heap, key=lambda x: x[0], reverse=True)

    # ---------------- CATEGORY RECOMMENDATIONS ----------------
    def get_category_recommendations(self, user_id):
        user = self.store.get_user(user_id)
        category_scores = {}

        for category in self.store.category_map.keys():
            category_scores[category] = 0

        for pid in user.purchases:
            product = self.store.get_product(pid)
            category_scores[product.category] += 5

        for search in user.searches:
            category_scores[search] += 3

        return sorted(category_scores.items(), key=lambda x: x[1], reverse=True)

    # ---------------- SIMILAR PRODUCTS ----------------
    def get_similar_products(self, product_id, n=3):
        base_product = self.store.get_product(product_id)
        heap = []

        for pid, product in self.store.product_map.items():
            if pid == product_id:
                continue

            score = 0

            # Same category
            if product.category == base_product.category:
                score += 5

            # Rating closeness
            score += (5 - abs(product.rating - base_product.rating))

            # ✅ FIX HERE ALSO
            heapq.heappush(heap, (score, pid, product))

            if len(heap) > n:
                heapq.heappop(heap)

        return sorted(heap, key=lambda x: x[0], reverse=True)

    # ---------------- FINAL DISPLAY ----------------
    def display_full_recommendations(self, user_id):
        user = self.store.get_user(user_id)

        print(f"\n🎯 FINAL RECOMMENDATIONS FOR {user.name.upper()}:\n")

        # -------- TOP PRODUCTS --------
        print("🔥 Top Recommended Products:\n")
        top_products = self.get_top_n_recommendations(user_id, 5)

        for i, (score, pid, product) in enumerate(top_products, 1):
            print(f"{i}. {product.name} | {product.category} | Score: {score:.2f}")

        # -------- CATEGORY --------
        print("\n📂 Recommended Categories:\n")
        categories = self.get_category_recommendations(user_id)

        for cat, score in categories[:3]:
            print(f"{cat} (Interest Score: {score})")

        # -------- SIMILAR PRODUCTS --------
        print("\n🔁 Similar Products to First Recommendation:\n")

        if top_products:
            first_product = top_products[0][2]  # updated index
            similar = self.get_similar_products(first_product.pid)

            for i, (score, pid, product) in enumerate(similar, 1):
                print(f"{i}. {product.name} | {product.category} | Similarity: {score:.2f}")