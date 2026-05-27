"""Data layer for the Netflix analysis web app."""

from functools import lru_cache
from pathlib import Path

import pandas as pd

from netflix_analysis import (
    clean_data,
    generate_insights,
    get_genre_counts,
    load_data,
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CLEANED_PATH = PROJECT_ROOT / "outputs" / "netflix_cleaned.csv"


@lru_cache(maxsize=1)
def get_dataframe() -> pd.DataFrame:
    if CLEANED_PATH.exists():
        df = pd.read_csv(CLEANED_PATH, parse_dates=["date_added"])
        df.columns = df.columns.str.strip().str.lower()
        return df
    return clean_data(load_data())


def get_summary_stats() -> dict:
    df = get_dataframe()
    total = len(df)
    movies = int((df["type"] == "Movie").sum())
    tv = int((df["type"] == "TV Show").sum())
    return {
        "total_titles": total,
        "movies": movies,
        "movies_pct": round(movies / total * 100, 1),
        "tv_shows": tv,
        "tv_pct": round(tv / total * 100, 1),
        "countries": int(df["primary_country"].nunique()),
        "genres": int(df["genres"].str.split(", ").explode().nunique()),
        "avg_release_year": round(df["release_year"].mean(), 0),
        "recent_pct": round((df["release_year"] >= 2015).mean() * 100, 1),
        "top_rating": df[df["rating"] != "Unknown"]["rating"].mode().iloc[0],
        "avg_movie_minutes": round(df["duration_minutes"].mean()),
    }


def get_chart_data() -> dict:
    df = get_dataframe()

    type_counts = df["type"].value_counts()
    release = (
        df.groupby(["release_year", "type"])
        .size()
        .unstack(fill_value=0)
        .reset_index()
    )
    release = release[release["release_year"] >= 1990]

    ratings = (
        df[df["rating"] != "Unknown"]
        .groupby(["rating", "type"])
        .size()
        .unstack(fill_value=0)
    )
    top_ratings = ratings.sum(axis=1).nlargest(10).index.tolist()
    ratings = ratings.loc[top_ratings]

    genres = get_genre_counts(df, 12)
    countries = df["primary_country"].value_counts().head(10)

    growth = (
        df.dropna(subset=["year_added"])
        .groupby("year_added")
        .size()
        .sort_index()
    )

    movies = df[df["type"] == "Movie"]["duration_minutes"].dropna()
    duration_bins = pd.cut(movies, bins=12).value_counts().sort_index()
    duration_labels = [f"{int(i.left)}-{int(i.right)}" for i in duration_bins.index]

    tv_seasons = (
        df[df["type"] == "TV Show"]["duration_seasons"]
        .dropna()
        .value_counts()
        .sort_index()
    )

    return {
        "content_type": {
            "labels": type_counts.index.tolist(),
            "values": type_counts.values.tolist(),
        },
        "release_years": {
            "years": release["release_year"].astype(int).tolist(),
            "movie": release.get("Movie", pd.Series(0, index=release.index))
            .astype(int)
            .tolist(),
            "tv": release.get("TV Show", pd.Series(0, index=release.index))
            .astype(int)
            .tolist(),
        },
        "ratings": {
            "labels": ratings.index.tolist(),
            "movie": ratings.get("Movie", pd.Series(0, index=ratings.index))
            .astype(int)
            .tolist(),
            "tv": ratings.get("TV Show", pd.Series(0, index=ratings.index))
            .astype(int)
            .tolist(),
        },
        "genres": {
            "labels": genres.index.tolist(),
            "values": genres.values.tolist(),
        },
        "countries": {
            "labels": countries.index.tolist(),
            "values": countries.values.tolist(),
        },
        "catalog_growth": {
            "years": [int(y) for y in growth.index.tolist()],
            "values": growth.values.tolist(),
        },
        "movie_duration": {
            "labels": duration_labels,
            "values": duration_bins.values.tolist(),
        },
        "tv_seasons": {
            "labels": [str(int(s)) for s in tv_seasons.index.tolist()],
            "values": tv_seasons.values.tolist(),
        },
    }


def get_insights() -> list[str]:
    return generate_insights(get_dataframe())


def search_titles(
    query: str = "",
    content_type: str = "",
    rating: str = "",
    country: str = "",
    page: int = 1,
    per_page: int = 20,
) -> dict:
    df = get_dataframe()
    mask = pd.Series(True, index=df.index)

    if query:
        q = query.lower()
        mask &= (
            df["title"].str.lower().str.contains(q, na=False)
            | df["director"].str.lower().str.contains(q, na=False)
            | df["cast"].str.lower().str.contains(q, na=False)
        )
    if content_type:
        mask &= df["type"] == content_type
    if rating:
        mask &= df["rating"] == rating
    if country:
        mask &= df["primary_country"] == country

    filtered = df[mask].sort_values("release_year", ascending=False)
    total = len(filtered)
    start = (page - 1) * per_page
    page_df = filtered.iloc[start : start + per_page]

    rows = []
    for _, row in page_df.iterrows():
        rows.append(
            {
                "title": row["title"],
                "type": row["type"],
                "release_year": int(row["release_year"]),
                "rating": row["rating"],
                "country": row["primary_country"],
                "duration": row["duration"],
                "genres": row["genres"],
                "description": (row["description"][:180] + "…")
                if len(str(row["description"])) > 180
                else row["description"],
            }
        )

    return {
        "items": rows,
        "total": total,
        "page": page,
        "per_page": per_page,
        "pages": max(1, (total + per_page - 1) // per_page),
    }


def get_filter_options() -> dict:
    df = get_dataframe()
    return {
        "types": sorted(df["type"].dropna().unique().tolist()),
        "ratings": sorted(
            df[df["rating"] != "Unknown"]["rating"].unique().tolist()
        ),
        "countries": df["primary_country"]
        .value_counts()
        .head(25)
        .index.tolist(),
    }
