print("SCRIPT STARTED ")

import argparse
import time
from scapper import fetch_events
from storage import upsert_events
from config import WAIT_TIME
from api_client import fetch_sample_api_data


def run(city):
    print(f"\nFetching events for {city}...")

    #  Web Scraping
    events = fetch_events(city)
    print(f"{len(events)} events scraped")

    upsert_events(events)
    print("Excel updated ")

    #  REST API call (for API experience)
    api_data = fetch_sample_api_data()
    print(f"Fetched {len(api_data)} records from REST API")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--city", help="City name (e.g. Delhi NCR)")

    args = parser.parse_args()

    #  If city not passed, ask user
    if args.city:
        city = args.city
    else:
        city = input("Enter city name: ").strip()

    while True:
        run(city)

        print(f"Waiting {WAIT_TIME} seconds...\n")
        time.sleep(WAIT_TIME)


if __name__ == "__main__":
    main()
