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

    # ---------------- DEBUG DISPLAY ----------------
    def display_scores(self, user_id):
        scores = self.generate_scores(user_id)
        print(f"\n📊 Similarity Scores for User {user_id}:\n")

        for pid, score in scores.items():
            product = self.store.get_product(pid)
            print(f"{product.name} → Score: {score:.2f}")