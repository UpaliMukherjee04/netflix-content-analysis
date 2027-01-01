from pathlib import Path
import pandas as pd


#cleaning data 

from src.cleaning import clean_data
RAW = Path("dataset/raw/netflix_titles.csv")
CLEAN = Path("dataset/processed/netflix_cleaned.csv")

def main():
    df = clean_data(pd.read_csv(RAW))
    CLEAN.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN, index=False)
    print("Saved", len(df), "rows to", CLEAN)

if __name__ == "__main__":
    main()