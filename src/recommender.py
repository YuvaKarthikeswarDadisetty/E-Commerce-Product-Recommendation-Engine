# src/recommender.py

import heapq


class Recommender:
    def __init__(self, data_store):
        self.store = data_store

    # ---------------- SIMILARITY SCORE ----------------
    def calculate_score(self, user, product):
        score = 0

        # 1. Category match with purchased items
        for pid in user.purchases:
            purchased_product = self.store.get_product(pid)
            if purchased_product and purchased_product.category == product.category:
                score += 5

        # 2. Category match with search history
        if product.category in user.searches:
            score += 3

        # 3. Cart relevance
        for pid in user.cart:
            cart_product = self.store.get_product(pid)
            if cart_product and cart_product.category == product.category:
                score += 4

        # 4. Product rating influence
        score += product.rating

        return score

    # ---------------- TOP-N USING HEAP ----------------
    def get_top_n_recommendations(self, user_id, n=5):
        user = self.store.get_user(user_id)

        heap = []  # min-heap

        for pid, product in self.store.product_map.items():

            # Skip purchased products
            if pid in user.purchases:
                continue

            score = self.calculate_score(user, product)

            # Push into heap
            heapq.heappush(heap, (score, product))

            # Maintain heap size = n
            if len(heap) > n:
                heapq.heappop(heap)

        # Convert heap → sorted list (highest first)
        result = sorted(heap, key=lambda x: x[0], reverse=True)

        return result

    # ---------------- DISPLAY ----------------
    def display_top_n(self, user_id, n=5):
        recommendations = self.get_top_n_recommendations(user_id, n)

        print(f"\n🔥 Top {n} Recommendations for User {user_id}:\n")

        for rank, (score, product) in enumerate(recommendations, start=1):
            print(f"{rank}. {product.name} | {product.category} | Score: {score:.2f}")