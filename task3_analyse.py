import os
import numpy as np
import pandas as pd


def main():
    # 1 — Load and Explore
    input_csv = os.path.join("data", "trends_clean.csv")
    df = pd.read_csv(input_csv)

    print("First 5 rows:")
    print(df.head(5))

    print(f"\nShape of DataFrame: {df.shape[0]} rows, {df.shape[1]} columns")

    avg_score = df["score"].mean()
    avg_comments = df["num_comments"].mean()
    print(f"Average score: {avg_score:.2f}")
    print(f"Average num_comments: {avg_comments:.2f}")

    # 2 — Basic Analysis with NumPy
    scores_arr = df["score"].to_numpy()
    comments_arr = df["num_comments"].to_numpy()

    mean_score = np.mean(scores_arr)
    median_score = np.median(scores_arr)
    std_score = np.std(scores_arr)
    max_score = np.max(scores_arr)
    min_score = np.min(scores_arr)

    print("\n--- NumPy Score Analysis ---")
    print(f"Mean score: {mean_score:.2f}")
    print(f"Median score: {median_score:.2f}")
    print(f"Standard deviation of score: {std_score:.2f}")
    print(f"Highest score: {max_score}")
    print(f"Lowest score: {min_score}")

    # Category with the most stories using NumPy
    categories, counts = np.unique(df["category"].to_numpy(), return_counts=True)
    top_cat_idx = np.argmax(counts)
    print(
        f"Category with most stories: {categories[top_cat_idx]} ({counts[top_cat_idx]} stories)"
    )

    # Story with the most comments using NumPy
    most_comments_idx = np.argmax(comments_arr)
    top_story_title = df.loc[most_comments_idx, "title"]
    top_story_comments = comments_arr[most_comments_idx]
    print(f"Most commented story: '{top_story_title}' ({top_story_comments} comments)")

    # 3 — Add New Columns
    df["engagement"] = df["num_comments"] / (df["score"] + 1)
    df["is_popular"] = df["score"] > mean_score

    # 4 — Save the Result
    os.makedirs("data", exist_ok=True)
    output_csv = os.path.join("data", "trends_analysed.csv")
    df.to_csv(output_csv, index=False, encoding="utf-8")

    print(f"\nSaved updated DataFrame ({len(df)} rows, {df.shape[1]} columns) to {output_csv}")


if __name__ == "__main__":
    main()
