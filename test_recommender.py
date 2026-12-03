import unittest

import pandas as pd

if __package__:
    from .recommender import recommend_movies
else:
    from recommender import recommend_movies


class RecommenderTests(unittest.TestCase):
    def setUp(self):
        self.movies = pd.DataFrame([
            {"title": "Space One", "genres": "science fiction", "overview": "space voyage and stars"},
            {"title": "Space Two", "genres": "science fiction", "overview": "space voyage with planets"},
            {"title": "Garden", "genres": "romance", "overview": "a garden and a family"},
        ])

    def test_returns_similar_title_not_query(self):
        results = recommend_movies("space one", self.movies, top_n=2)
        self.assertEqual(results[0][0], "Space Two")
        self.assertNotIn("Space One", [title for title, _ in results])

    def test_unknown_title_is_explicit(self):
        with self.assertRaisesRegex(ValueError, "Movie not found"):
            recommend_movies("missing", self.movies)

    def test_invalid_count_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "at least 1"):
            recommend_movies("Space One", self.movies, 0)


if __name__ == "__main__":
    unittest.main()
