import os
import pandas as pd
import matplotlib.pyplot as plt


def shorten_title(title, max_len=50):
    """Shorten titles longer than max_len characters."""
    title = str(title)
    if len(title) > max_len:
        return title[: max_len - 3] + "..."
    return title


def main():
    # 1 — Setup
    input_csv = os.path.join("data", "trends_analysed.csv")
    df = pd.read_csv(input_csv)

    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)

    # Prepare data for Chart 1: Top 10 Stories by Score
    top_10 = df.nlargest(10, "score").sort_values("score", ascending=True)
    short_titles = top_10["title"].apply(lambda t: shorten_title(t, 50))

    # Prepare data for Chart 2: Stories per Category
    cat_counts = df["category"].value_counts()
    bar_colors = ["#4E79A7", "#F28E2B", "#E15759", "#76B7B2", "#59A14F"][: len(cat_counts)]

    # Prepare data for Chart 3: Score vs Comments (Popular vs Non-Popular)
    popular = df[df["is_popular"] == True]
    non_popular = df[df["is_popular"] == False]

    # ---------------------------------------------------------
    # 2 — Chart 1: Top 10 Stories by Score
    # ---------------------------------------------------------
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    ax1.barh(short_titles, top_10["score"], color="#4E79A7")
    ax1.set_title("Top 10 Stories by Score", fontsize=14, fontweight="bold")
    ax1.set_xlabel("Score (Upvotes)", fontsize=11)
    ax1.set_ylabel("Story Title", fontsize=11)
    ax1.grid(axis="x", linestyle="--", alpha=0.5)
    plt.tight_layout()

    chart1_path = os.path.join(output_dir, "chart1_top_stories.png")
    plt.savefig(chart1_path, dpi=300)
    plt.show()
    plt.close(fig1)
    print(f"Saved {chart1_path}")

    # ---------------------------------------------------------
    # 3 — Chart 2: Stories per Category
    # ---------------------------------------------------------
    fig2, ax2 = plt.subplots(figsize=(8, 5))
    ax2.bar(cat_counts.index, cat_counts.values, color=bar_colors)
    ax2.set_title("Stories per Category", fontsize=14, fontweight="bold")
    ax2.set_xlabel("Category", fontsize=11)
    ax2.set_ylabel("Number of Stories", fontsize=11)
    ax2.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()

    chart2_path = os.path.join(output_dir, "chart2_categories.png")
    plt.savefig(chart2_path, dpi=300)
    plt.show()
    plt.close(fig2)
    print(f"Saved {chart2_path}")

    # ---------------------------------------------------------
    # 4 — Chart 3: Score vs Comments
    # ---------------------------------------------------------
    fig3, ax3 = plt.subplots(figsize=(8, 6))
    ax3.scatter(
        non_popular["score"],
        non_popular["num_comments"],
        color="#7F7F7F",
        alpha=0.7,
        label="Non-Popular (<= Avg Score)",
    )
    ax3.scatter(
        popular["score"],
        popular["num_comments"],
        color="#E15759",
        alpha=0.85,
        label="Popular (> Avg Score)",
    )
    ax3.set_title("Score vs Comments", fontsize=14, fontweight="bold")
    ax3.set_xlabel("Score (Upvotes)", fontsize=11)
    ax3.set_ylabel("Number of Comments", fontsize=11)
    ax3.legend()
    ax3.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()

    chart3_path = os.path.join(output_dir, "chart3_scatter.png")
    plt.savefig(chart3_path, dpi=300)
    plt.show()
    plt.close(fig3)
    print(f"Saved {chart3_path}")

    # ---------------------------------------------------------
    # Bonus — Combined Dashboard
    # ---------------------------------------------------------
    fig_dash, axes = plt.subplots(2, 2, figsize=(16, 11))
    fig_dash.suptitle("TrendPulse Dashboard", fontsize=18, fontweight="bold")

    # Top-Left: Top 10 Stories
    axes[0, 0].barh(short_titles, top_10["score"], color="#4E79A7")
    axes[0, 0].set_title("Top 10 Stories by Score", fontsize=12, fontweight="bold")
    axes[0, 0].set_xlabel("Score (Upvotes)")
    axes[0, 0].set_ylabel("Story Title")
    axes[0, 0].grid(axis="x", linestyle="--", alpha=0.5)

    # Top-Right: Stories per Category
    axes[0, 1].bar(cat_counts.index, cat_counts.values, color=bar_colors)
    axes[0, 1].set_title("Stories per Category", fontsize=12, fontweight="bold")
    axes[0, 1].set_xlabel("Category")
    axes[0, 1].set_ylabel("Number of Stories")
    axes[0, 1].grid(axis="y", linestyle="--", alpha=0.5)

    # Bottom-Left: Score vs Comments
    axes[1, 0].scatter(
        non_popular["score"],
        non_popular["num_comments"],
        color="#7F7F7F",
        alpha=0.7,
        label="Non-Popular",
    )
    axes[1, 0].scatter(
        popular["score"],
        popular["num_comments"],
        color="#E15759",
        alpha=0.85,
        label="Popular",
    )
    axes[1, 0].set_title("Score vs Comments", fontsize=12, fontweight="bold")
    axes[1, 0].set_xlabel("Score (Upvotes)")
    axes[1, 0].set_ylabel("Number of Comments")
    axes[1, 0].legend()
    axes[1, 0].grid(True, linestyle="--", alpha=0.5)

    # Bottom-Right: Summary Stats Panel
    axes[1, 1].axis("off")
    summary_text = (
        f"Pipeline Summary\n"
        f"{'-' * 28}\n"
        f"Total Cleaned Stories : {len(df)}\n"
        f"Popular Stories       : {len(popular)}\n"
        f"Average Score         : {df['score'].mean():.1f}\n"
        f"Median Score          : {df['score'].median():.1f}\n"
        f"Highest Score         : {df['score'].max()}\n"
        f"Average Comments      : {df['num_comments'].mean():.1f}\n"
        f"Top Category          : {cat_counts.index[0]} ({cat_counts.values[0]})"
    )
    axes[1, 1].text(
        0.1,
        0.5,
        summary_text,
        fontsize=12,
        family="monospace",
        verticalalignment="center",
        bbox=dict(boxstyle="round,pad=1", facecolor="#F4F6F8", edgecolor="#CCCCCC"),
    )

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    dashboard_path = os.path.join(output_dir, "dashboard.png")
    plt.savefig(dashboard_path, dpi=300)
    plt.show()
    plt.close(fig_dash)
    print(f"Saved {dashboard_path}")


if __name__ == "__main__":
    main()
