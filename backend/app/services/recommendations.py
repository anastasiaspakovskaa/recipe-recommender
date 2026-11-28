def calculate_match_score(recipe_ingredient_ids: list[int], user_ingredient_ids: list[int]):
    if not recipe_ingredient_ids:
        raise ValueError("No ingredients in the recipe provided")
    
    matching = len(set(recipe_ingredient_ids) & set(user_ingredient_ids))
    missing = len(recipe_ingredient_ids) - matching
    score = matching / len(recipe_ingredient_ids)
    return score, matching, missing