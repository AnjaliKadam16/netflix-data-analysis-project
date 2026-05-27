"""
Netflix Data Analysis Project
Data cleaning, EDA, visual dashboards, and actionable insights.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "netflix_titles.csv"
OUTPUT_DIR = PROJECT_ROOT / "outputs"

sns.set_theme(style="whitegrid", palette="husl")
plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["figure.dpi"] = 100


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    print(f"Loaded {len(df):,} rows × {len(df.columns)} columns")
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and engineer features for analysis."""
    clean = df.copy()

    # Standardize column names
    clean.columns = clean.columns.str.strip().str.lower()

    # Parse date_added
    clean["date_added"] = pd.to_datetime(clean["date_added"], errors="coerce")
    clean["year_added"] = clean["date_added"].dt.year
    clean["month_added"] = clean["date_added"].dt.month

    # Duration: minutes for movies, seasons for TV shows
    duration_num = pd.to_numeric(
        clean["duration"].str.extract(r"(\d+)", expand=False), errors="coerce"
    )
    clean["duration_minutes"] = duration_num.where(
        clean["duration"].str.contains("min", na=False)
    )
    clean["duration_seasons"] = duration_num.where(
        clean["duration"].str.contains("Season", na=False)
    )

    # Primary country (first listed)
    clean["primary_country"] = clean["country"].str.split(",").str[0].str.strip()

    # Explode genres from listed_in
    clean["genres"] = clean["listed_in"].fillna("Unknown")

    # Fill missing categorical fields
    for col in ["director", "cast", "country", "rating"]:
        clean[col] = clean[col].fillna("Unknown")

    # Drop rows with invalid release year
    clean = clean[(clean["release_year"] >= 1920) & (clean["release_year"] <= 2025)]

    print("\n--- Data Quality Summary ---")
    print(f"Rows after cleaning: {len(clean):,}")
    print(clean[["director", "cast", "country", "rating"]].eq("Unknown").sum())
    print(f"Missing date_added: {clean['date_added'].isna().sum()}")

    return clean


def get_genre_counts(df: pd.DataFrame, top_n: int = 15) -> pd.Series:
    genre_list = df["genres"].str.split(", ").explode()
    return genre_list.value_counts().head(top_n)


def plot_content_type_distribution(df: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    type_counts = df["type"].value_counts()
    axes[0].pie(
        type_counts,
        labels=type_counts.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=sns.color_palette("husl", 2),
    )
    axes[0].set_title("Movies vs TV Shows")

    sns.countplot(data=df, x="type", hue="type", ax=axes[1], legend=False)
    axes[1].set_title("Content Count by Type")
    axes[1].set_xlabel("Type")
    axes[1].set_ylabel("Count")

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "01_content_type_distribution.png", bbox_inches="tight")
    plt.close()


def plot_release_year_trends(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(12, 6))

    yearly = df.groupby(["release_year", "type"]).size().unstack(fill_value=0)
    yearly.plot(kind="area", stacked=True, ax=ax, alpha=0.8)
    ax.set_title("Content by Release Year and Type")
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Number of Titles")
    ax.legend(title="Type")
    ax.set_xlim(1990, df["release_year"].max())

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "02_release_year_trends.png", bbox_inches="tight")
    plt.close()


def plot_rating_analysis(df: pd.DataFrame) -> None:
    rating_order = df["rating"].value_counts().index.tolist()
    rated = df[df["rating"] != "Unknown"]

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    sns.countplot(
        data=rated,
        y="rating",
        order=rating_order[:12],
        hue="type",
        ax=axes[0],
    )
    axes[0].set_title("Rating Distribution by Content Type")
    axes[0].set_xlabel("Count")

    rating_by_type = (
        rated.groupby(["rating", "type"]).size().unstack(fill_value=0)
    )
    rating_by_type.head(10).plot(kind="barh", stacked=True, ax=axes[1])
    axes[1].set_title("Top Ratings: Movies vs TV Shows")
    axes[1].set_xlabel("Count")

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "03_rating_analysis.png", bbox_inches="tight")
    plt.close()


def plot_genre_analysis(df: pd.DataFrame) -> None:
    top_genres = get_genre_counts(df, top_n=12)

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    top_genres.plot(kind="barh", ax=axes[0], color=sns.color_palette("husl", 12))
    axes[0].set_title("Top 12 Genres on Netflix")
    axes[0].set_xlabel("Number of Titles")
    axes[0].invert_yaxis()

    movies = df[df["type"] == "Movie"]
    tv = df[df["type"] == "TV Show"]
    movie_genres = get_genre_counts(movies, 8)
    tv_genres = get_genre_counts(tv, 8)

    x = np.arange(len(movie_genres))
    width = 0.35
    axes[1].barh(x - width / 2, movie_genres.values, width, label="Movie")
    axes[1].barh(x + width / 2, tv_genres.reindex(movie_genres.index, fill_value=0).values, width, label="TV Show")
    axes[1].set_yticks(x)
    axes[1].set_yticklabels(movie_genres.index, fontsize=8)
    axes[1].set_title("Genre Comparison: Movies vs TV")
    axes[1].legend()
    axes[1].invert_yaxis()

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "04_genre_analysis.png", bbox_inches="tight")
    plt.close()


def plot_country_and_growth(df: pd.DataFrame) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    top_countries = df["primary_country"].value_counts().head(10)
    top_countries.plot(kind="bar", ax=axes[0], color=sns.color_palette("husl", 10))
    axes[0].set_title("Top 10 Production Countries")
    axes[0].set_xlabel("Country")
    axes[0].set_ylabel("Titles")
    axes[0].tick_params(axis="x", rotation=45)

    added = df.dropna(subset=["year_added"])
    growth = added.groupby("year_added").size()
    growth.plot(kind="line", marker="o", ax=axes[1], linewidth=2)
    axes[1].set_title("Titles Added to Netflix by Year")
    axes[1].set_xlabel("Year Added")
    axes[1].set_ylabel("New Titles")

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "05_country_and_catalog_growth.png", bbox_inches="tight")
    plt.close()


def plot_duration_analysis(df: pd.DataFrame) -> None:
    movies = df[df["type"] == "Movie"].dropna(subset=["duration_minutes"])

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    sns.histplot(movies["duration_minutes"], bins=30, kde=True, ax=axes[0])
    axes[0].set_title("Movie Duration Distribution (minutes)")
    axes[0].set_xlabel("Minutes")

    tv = df[df["type"] == "TV Show"].dropna(subset=["duration_seasons"])
    sns.countplot(data=tv, x="duration_seasons", ax=axes[1])
    axes[1].set_title("TV Shows by Number of Seasons")
    axes[1].set_xlabel("Seasons")

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "06_duration_analysis.png", bbox_inches="tight")
    plt.close()


def generate_insights(df: pd.DataFrame) -> list[str]:
    """Derive actionable insights from the cleaned dataset."""
    insights = []
    total = len(df)
    movies = (df["type"] == "Movie").sum()
    tv = (df["type"] == "TV Show").sum()
    insights.append(
        f"Catalog split: {movies / total:.1%} Movies ({movies:,}) vs "
        f"{tv / total:.1%} TV Shows ({tv:,})."
    )

    top_genre = get_genre_counts(df, 1).index[0]
    insights.append(f"Dominant genre category: '{top_genre}' leads the catalog.")

    recent = df[df["release_year"] >= 2015]
    insights.append(
        f"{len(recent) / total:.1%} of titles were released in 2015 or later — "
        "Netflix favors recent content."
    )

    top_rating = df[df["rating"] != "Unknown"]["rating"].mode().iloc[0]
    insights.append(f"Most common rating: {top_rating}.")

    top_country = df["primary_country"].value_counts().index[0]
    us_share = (df["primary_country"] == "United States").mean()
    insights.append(
        f"Top production country: {top_country} ({us_share:.1%} of titles are US-based)."
    )

    added = df.dropna(subset=["year_added"])
    if not added.empty:
        peak_year = added["year_added"].value_counts().idxmax()
        peak_count = added["year_added"].value_counts().max()
        insights.append(
            f"Peak catalog growth: {peak_count:,} titles added in {int(peak_year)}."
        )

    avg_movie_len = df["duration_minutes"].mean()
    if not np.isnan(avg_movie_len):
        insights.append(f"Average movie length: {avg_movie_len:.0f} minutes.")

    mature = df["rating"].isin(["TV-MA", "R", "TV-14"]).mean()
    insights.append(
        f"{mature:.1%} of catalog is mature-rated (TV-MA, R, TV-14) — "
        "strong focus on adult audiences."
    )

    return insights


def run_analysis() -> pd.DataFrame:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("NETFLIX DATA ANALYSIS PROJECT")
    print("=" * 60)

    raw = load_data()
    df = clean_data(raw)

    print("\n--- Exploratory Statistics ---")
    print(df[["type", "release_year", "rating"]].describe(include="all"))
    print("\nTop 5 genres:")
    print(get_genre_counts(df, 5))

    print("\n--- Generating Visual Dashboards ---")
    plot_content_type_distribution(df)
    plot_release_year_trends(df)
    plot_rating_analysis(df)
    plot_genre_analysis(df)
    plot_country_and_growth(df)
    plot_duration_analysis(df)
    print(f"Charts saved to: {OUTPUT_DIR.resolve()}")

    print("\n--- Actionable Insights ---")
    for i, insight in enumerate(generate_insights(df), 1):
        print(f"{i}. {insight}")

    # Export cleaned data and insights report
    df.to_csv(OUTPUT_DIR / "netflix_cleaned.csv", index=False)
    with open(OUTPUT_DIR / "insights_report.txt", "w", encoding="utf-8") as f:
        f.write("Netflix Data Analysis — Key Insights\n")
        f.write("=" * 50 + "\n\n")
        for i, insight in enumerate(generate_insights(df), 1):
            f.write(f"{i}. {insight}\n")

    print("\nAnalysis complete.")
    return df


if __name__ == "__main__":
    run_analysis()
