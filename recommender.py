"""Content-based movie recommendations using TF-IDF and cosine similarity."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DEFAULT_CSV = Path(__file__).with_name("movies.csv")
REQUIRED_COLUMNS = {"title", "genres", "overview"}


def load_movies(csv_path: Path = DEFAULT_CSV) -> pd.DataFrame:
    movies = pd.read_csv(csv_path)
    missing = REQUIRED_COLUMNS.difference(movies.columns)
    if missing:
        raise ValueError(f"CSV is missing required columns: {', '.join(sorted(missing))}")
    if movies.empty:
        raise ValueError("The movie CSV contains no rows.")
    movies = movies.copy()
    movies["title"] = movies["title"].fillna("").astype(str).str.strip()
    if (movies["title"] == "").any():
        raise ValueError("Every movie row must have a non-empty title.")
    return movies


def recommend_movies(
    title: str, movies: pd.DataFrame, top_n: int = 5
) -> list[tuple[str, float]]:
    """Return title/similarity pairs, excluding the selected movie itself."""
    if top_n < 1:
        raise ValueError("top_n must be at least 1.")
    if not REQUIRED_COLUMNS.issubset(movies.columns):
        raise ValueError("movies must contain title, genres, and overview columns.")

    movies = movies.reset_index(drop=True)
    matches = [
        index for index, movie_title in enumerate(movies["title"])
        if str(movie_title).casefold() == title.strip().casefold()
    ]
    if not matches:
        raise ValueError(f"Movie not found: {title}")
    selected_index = matches[0]

    metadata = (
        movies["genres"].fillna("").astype(str) + " "
        + movies["overview"].fillna("").astype(str)
    )
    vectors = TfidfVectorizer(stop_words="english", ngram_range=(1, 2)).fit_transform(metadata)
    scores = cosine_similarity(vectors[selected_index], vectors).ravel()
    ranked_indices = sorted(
        (i for i in range(len(movies)) if i != selected_index),
        key=lambda i: (-scores[i], str(movies.iloc[i]["title"]).casefold()),
    )
    return [
        (str(movies.iloc[index]["title"]), float(scores[index]))
        for index in ranked_indices[:top_n]
    ]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Find movies similar to a title in the CSV.")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="Movie CSV file")
    parser.add_argument("--title", help="Title to search; omit to enter it interactively")
    parser.add_argument("--top", type=int, default=5, help="Number of recommendations (default: 5)")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.top < 1:
        raise SystemExit("--top must be at least 1")
    movies = load_movies(args.csv)
    title = args.title if args.title is not None else input("Enter a movie title: ")
    try:
        recommendations = recommend_movies(title, movies, args.top)
    except ValueError as error:
        raise SystemExit(str(error)) from error
    print(f"\nMovies similar to {title.strip()!r}:")
    for rank, (name, score) in enumerate(recommendations, start=1):
        print(f"{rank}. {name} (cosine similarity: {score:.3f})")


if __name__ == "__main__":
    main()
