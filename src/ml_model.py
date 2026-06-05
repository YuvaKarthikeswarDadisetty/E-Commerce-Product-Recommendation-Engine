# src/ml_model.py

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity


class MLRecommender:
    def __init__(self, data_store):
        self.store = data_store
        self.user_item_matrix = None
        self.similarity_matrix = None

    def build_matrix(self):
        users = self.store.user_map.keys()
        products = self.store.product_map.keys()

        data = []

        for uid in users:
            user = self.store.get_user(uid)
            row = []

            for pid in products:
                if pid in user.purchases:
                    row.append(1)
                else:
                    row.append(0)

            data.append(row)

        self.user_item_matrix = pd.DataFrame(data, index=users, columns=products)

    def compute_similarity(self):
        self.similarity_matrix = cosine_similarity(self.user_item_matrix)

    def recommend(self, user_id, top_n=5):
        if self.user_item_matrix is None:
            self.build_matrix()
            self.compute_similarity()

        user_index = list(self.user_item_matrix.index).index(user_id)

        similarity_scores = list(enumerate(self.similarity_matrix[user_index]))
        similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)

        similar_users = [i[0] for i in similarity_scores[1:]]

        recommendations = set()

        for sim_user in similar_users:
            user_row = self.user_item_matrix.iloc[sim_user]
            for pid, val in user_row.items():
                if val == 1:
                    recommendations.add(pid)

        return list(recommendations)[:top_n]