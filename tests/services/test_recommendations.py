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


def test_rank_recipes_order():
    user_ingredient_ids = [1, 2, 3, 5]

    recipes = [
        {"id": 1, "name": "Omelette", "ingredients": [1, 2, 3]},
        {"id": 2, "name": "Chicken Rice", "ingredients": [1, 2, 4, 5]},
        {"id": 3, "name": "Pancakes", "ingredients": [6, 7, 8]},
    ]

    result = rec.rank_recipes(recipes, user_ingredient_ids)

    assert [recipe["id"] for recipe in result] == [1, 2, 3]


def test_rank_recipes_scores():
    user_ingredient_ids = [1, 2, 3, 5]

    recipes = [
        {"id": 1, "name": "Omelette", "ingredients": [1, 2, 3]},
        {"id": 2, "name": "Chicken Rice", "ingredients": [1, 2, 4, 5]},
        {"id": 3, "name": "Pancakes", "ingredients": [6, 7, 8]},
    ]

    result = rec.rank_recipes(recipes, user_ingredient_ids)

    assert [recipe["score"] for recipe in result] == [1.0, 0.75, 0.0]


def test_rank_recipes_missing_ingredients():
    user_ingredient_ids = [1, 2, 3, 5]

    recipes = [
        {"id": 1, "name": "Omelette", "ingredients": [1, 2, 3]},
        {"id": 2, "name": "Chicken Rice", "ingredients": [1, 2, 4, 5]},
        {"id": 3, "name": "Pancakes", "ingredients": [6, 7, 8]},
    ]

    result = rec.rank_recipes(recipes, user_ingredient_ids)

    assert [recipe["missing_ingredient_ids"] for recipe in result] == [
        [],
        [4],
        [6, 7, 8]
    ]


def test_rank_recipes_empty_list():
    result = rec.rank_recipes([], [1, 2, 3])

    assert result == []


def test_rank_recipes_same_score():
    user_ingredient_ids = [1, 2, 3]

    recipes = [
        {"id": 1, "name": "Recipe A", "ingredients": [1, 2, 3, 4]},
        {"id": 2, "name": "Recipe B", "ingredients": [1, 2]},
    ]

    result = rec.rank_recipes(recipes, user_ingredient_ids)

    assert [recipe["id"] for recipe in result] == [2, 1]