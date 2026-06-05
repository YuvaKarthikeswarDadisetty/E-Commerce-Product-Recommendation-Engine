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

    # Display full recommendation system
    recommender.display_full_recommendations(user_id)


if __name__ == "__main__":
    main()