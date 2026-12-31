import os
import glob
import pandas as pd


def get_latest_json_file(data_dir="data"):
    """Find the most recent trends_YYYYMMDD.json file in the data folder."""
    pattern = os.path.join(data_dir, "trends_*.json")
    files = sorted(glob.glob(pattern))
    if not files:
        raise FileNotFoundError(f"No JSON files matching '{pattern}' found.")
    return files[-1]


def main():
    # 1 — Load the JSON File
    json_path = get_latest_json_file("data")
    print(f"Loading data from: {json_path}")
    df = pd.read_json(json_path)
    print(f"Rows loaded: {len(df)}")

    # 2 — Clean the Data
    # Remove duplicate post_id rows
    df = df.drop_duplicates(subset=["post_id"], keep="first")

    # Drop rows where post_id, title, or score is missing
    df = df.dropna(subset=["post_id", "title", "score"])

    # Ensure score and num_comments are integers (fill missing num_comments with 0 first)
    df["score"] = pd.to_numeric(df["score"], errors="coerce")
    df = df.dropna(subset=["score"])
    df["score"] = df["score"].astype(int)

    df["num_comments"] = pd.to_numeric(df["num_comments"], errors="coerce").fillna(0).astype(int)

    # Remove low-quality stories where score < 5
    df = df[df["score"] >= 5]

    # Strip extra spaces from the title column
    df["title"] = df["title"].astype(str).str.strip()

    # Reset index after filtering
    df = df.reset_index(drop=True)
    print(f"Rows remaining after cleaning: {len(df)}")

    # 3 — Save as CSV
    os.makedirs("data", exist_ok=True)
    output_csv = os.path.join("data", "trends_clean.csv")
    df.to_csv(output_csv, index=False, encoding="utf-8")

    print(f"\nSaved {len(df)} cleaned rows to {output_csv}")

    # Quick summary: stories per category
    print("\nStories per category:")
    category_counts = df["category"].value_counts()
    for category, count in category_counts.items():
        print(f"  {category}: {count}")


if __name__ == "__main__":
    main()
