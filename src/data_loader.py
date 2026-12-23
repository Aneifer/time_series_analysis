from pathlib import Path

from kaggle.api.kaggle_api_extended import KaggleApi

RAW_DATA_DIR = Path(__file__).resolve().parents[1] / "data/raw"
DATASETS = {
    "mikegsmith/ts-course-data": "course",
    "ryanholbrook/linear-regression-with-time-series": "competition",
}


def download_data(datasets: dict[str, str], target_dir: Path) -> None:
    """Download each Kaggle dataset into its own subfolder."""
    api = KaggleApi()
    api.authenticate()
    for name, subfolder in datasets.items():
        path = target_dir / subfolder
        path.mkdir(parents=True, exist_ok=True)
        api.dataset_download_files(name, path=path, unzip=True)
        print(f"Saved {name} to {path}")


if __name__ == "__main__":
    download_data(DATASETS, RAW_DATA_DIR)
