"""Collect, clean and save updated NYC changing station datasets."""

import os
from pathlib import Path
from getpass import getpass
import nycchanging_gw2539 as nyc


def main():
    """Recollect data from both APIs and save three CSV files."""

    if not os.getenv("CENSUS_API_KEY"):
        os.environ["CENSUS_API_KEY"] = getpass("Enter Census API key: ")

    restrooms = nyc.fetch_restrooms()
    acs = nyc.fetch_population()

    operational = nyc.clean_restrooms(restrooms)
    children = nyc.clean_population(acs)

    station_counts = nyc.summarize_by_borough(operational)
    results = nyc.calculate_availability(station_counts, children)

    data_dir = Path(__file__).resolve().parents[1] / "src/nycchanging_gw2539/data"
    data_dir.mkdir(parents=True, exist_ok=True)

    datasets = {"restrooms": operational,
                "population": children,
                "availability": results}

    for name, data in datasets.items():
        data.to_csv(data_dir / f"{name}.csv", index=False)
        print(f"Saved {name}.csv: {len(data)} records")


if __name__ == "__main__":
    main()