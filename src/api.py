# src/api.py
from flask import render_template
from flask import Flask, jsonify
from src.data_store import DataStore
from src.recommender import Recommender

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")   # ✅ ADD THIS
)
# Initialize system
store = DataStore()
recommender = Recommender(store)

@app.route("/ui")
def ui():
    return render_template("index.html")

@app.route("/")
def home():
    return jsonify({"message": "E-Commerce Recommendation API Running 🚀"})


@app.route("/recommend/<int:user_id>")
def recommend(user_id):
    try:
        recommendations = recommender.get_top_n_recommendations(user_id, 5)

        result = []
        for score, pid, product in recommendations:
            result.append({
                "product_id": pid,
                "name": product.name,
                "category": product.category,
                "score": round(score, 2)
            })

        return jsonify({"user_id": user_id, "recommendations": result})

    except Exception as e:
        return jsonify({"error": str(e)})


@app.route("/similar/<int:product_id>")
def similar(product_id):
    similar_products = recommender.get_similar_products(product_id)

    result = []
    for score, pid, product in similar_products:
        result.append({
            "product_id": pid,
            "name": product.name,
            "category": product.category,
            "similarity": round(score, 2)
        })

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)