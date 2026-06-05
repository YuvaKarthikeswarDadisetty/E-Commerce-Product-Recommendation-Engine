# main.py

from src.data_store import DataStore
from src.recommender import Recommender
from src.report_generator import ReportGenerator


def main():
    print("🚀 E-Commerce Recommendation Engine Started\n")

    # Initialize Data Store
    store = DataStore()

    # Initialize Recommender
    recommender = Recommender(store)

    # Initialize Report Generator
    report_gen = ReportGenerator(recommender)

    # Select user
    user_id = 101

    # Display recommendations
    recommender.display_full_recommendations(user_id)

    # Generate report file
    filename = report_gen.generate_report(user_id)

    print(f"\n📄 Report generated successfully: {filename}")


if __name__ == "__main__":
    main()