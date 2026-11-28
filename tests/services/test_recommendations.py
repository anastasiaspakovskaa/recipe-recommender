# python -m pytest tests/services/test_recommendations.py -v

import pytest
import backend.app.services.recommendations as rec


def test_all_ingredients_available():
    assert rec.calculate_match_score(
        [1, 2, 3],
        [1, 2, 3, 4]
    ) == (1.0, 3, 0)


def test_partial_match():
    assert rec.calculate_match_score(
        [1, 2, 3, 4],
        [1, 2]
    ) == (0.5, 2, 2)


def test_no_matching_ingredients():
    assert rec.calculate_match_score(
        [1, 2, 3],
        [4, 5]
    ) == (0.0, 0, 3)


def test_empty_recipe_raises_value_error():
    with pytest.raises(ValueError):
        rec.calculate_match_score([], [1, 2])