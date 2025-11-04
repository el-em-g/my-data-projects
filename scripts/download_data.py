#!/usr/bin/env python3
"""
Download the World Happiness dataset from Kaggle.

Before running this script, make sure you have:
1. Installed the kaggle package: pip install kaggle
2. Set up your Kaggle API credentials (see KAGGLE_SETUP.md)
"""

import os
import subprocess
import sys
from pathlib import Path


def main():
    """Download and extract the World Happiness dataset."""

    # Define paths
    project_root = Path(__file__).parent.parent
    data_raw_dir = project_root / "data" / "raw"

    # Ensure data/raw directory exists
    data_raw_dir.mkdir(parents=True, exist_ok=True)

    # Dataset information
    dataset = "yadiraespinoza/world-happiness-2015-2024"

    print("=" * 60)
    print("World Happiness Dataset Downloader")
    print("=" * 60)
    print(f"\nDataset: {dataset}")
    print(f"Destination: {data_raw_dir}")
    print("\nStarting download...\n")

    try:
        # Download and unzip the dataset
        subprocess.run(
            [
                "kaggle", "datasets", "download",
                "-d", dataset,
                "-p", str(data_raw_dir),
                "--unzip"
            ],
            check=True
        )

        print("\n" + "=" * 60)
        print("✓ Download completed successfully!")
        print("=" * 60)
        print("\nFiles downloaded to:", data_raw_dir)
        print("\nFiles in data/raw:")
        for file in sorted(data_raw_dir.glob("*")):
            if file.is_file() and not file.name.startswith('.'):
                size = file.stat().st_size / 1024  # Size in KB
                print(f"  - {file.name} ({size:.1f} KB)")

        print("\nNext steps:")
        print("1. Open notebooks/02_world_happiness_analysis.ipynb")
        print("2. Run the cells to explore the data")
        print("3. Start your analysis!")

    except subprocess.CalledProcessError as e:
        print("\n" + "=" * 60)
        print("✗ Error downloading dataset")
        print("=" * 60)
        print("\nPlease make sure:")
        print("1. You have set up Kaggle API credentials (see KAGGLE_SETUP.md)")
        print("2. You have accepted the dataset terms on Kaggle's website")
        print("3. You have internet connectivity")
        print(f"\nError details: {e}")
        sys.exit(1)

    except FileNotFoundError:
        print("\n" + "=" * 60)
        print("✗ Kaggle command not found")
        print("=" * 60)
        print("\nPlease install the Kaggle package:")
        print("  pip install kaggle")
        sys.exit(1)


if __name__ == "__main__":
    main()
