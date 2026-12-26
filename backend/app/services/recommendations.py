def calculate_match_score(recipe_ingredient_ids: list[int], user_ingredient_ids: list[int]):
    if not recipe_ingredient_ids:
        raise ValueError("No ingredients in the recipe provided")
    
    matching = len(set(recipe_ingredient_ids) & set(user_ingredient_ids))
    missing = len(recipe_ingredient_ids) - matching
    score = matching / len(recipe_ingredient_ids)
    return score, matching, missing


def rank_recipes(recipes: list, user_ingredient_ids: list[int]) -> list:
    results = []

    for recipe in recipes:
        recipe_ingredient_ids = recipe["ingredients"]

        score, matching, missing = calculate_match_score(recipe_ingredient_ids, user_ingredient_ids)
        missing_ingredients =  set(recipe_ingredient_ids) - set(user_ingredient_ids)
        result = {
                    "id": recipe["id"],
                    "name": recipe["name"],
                    "score": score,
                    "matching_count": matching,
                    "missing_count": missing,
                    "missing_ingredient_ids": sorted(missing_ingredients)
                }
        
        results.append(result) 

    results.sort(key=lambda recipe: (-recipe["score"], recipe["missing_count"]))
    return results