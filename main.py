# main.py

from src.data_store import DataStore
from src.recommender import Recommender


def main():
    print("🚀 E-Commerce Recommendation Engine Started\n")

    # Initialize Data Store
    store = DataStore()

    # Initialize Recommender
    recommender = Recommender(store)

    # Select user
    user_id = 101

    print(f"👤 Generating TOP-N recommendations for User {user_id}\n")

    # Display Top N recommendations
    recommender.display_top_n(user_id, n=5)


if __name__ == "__main__":
    main()