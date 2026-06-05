# src/recommender.py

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

    # ---------------- GENERATE SCORES ----------------
    def generate_scores(self, user_id):
        user = self.store.get_user(user_id)
        scores = {}

        for pid, product in self.store.product_map.items():

            # Skip already purchased products
            if pid in user.purchases:
                continue

            score = self.calculate_score(user, product)
            scores[pid] = score

        return scores

    # ---------------- SORT & RANK ----------------
    def rank_products(self, user_id):
        scores = self.generate_scores(user_id)

        # Convert dictionary → list of tuples
        scored_list = []

        for pid, score in scores.items():
            product = self.store.get_product(pid)
            scored_list.append((product, score))

        # Sort by score (descending)
        scored_list.sort(key=lambda x: x[1], reverse=True)

        return scored_list

    # ---------------- DISPLAY RANKED PRODUCTS ----------------
    def display_ranked_products(self, user_id):
        ranked_products = self.rank_products(user_id)

        print(f"\n🏆 Ranked Recommendations for User {user_id}:\n")

        for rank, (product, score) in enumerate(ranked_products, start=1):
            print(f"{rank}. {product.name} | {product.category} | Score: {score:.2f}")