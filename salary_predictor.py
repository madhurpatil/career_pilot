def estimate_salary(skill_count, semantic_score):

    base_salary = 3   # fresher base (India context)

    skill_bonus = skill_count * 0.6
    semantic_bonus = semantic_score * 0.04

    predicted = base_salary + skill_bonus + semantic_bonus

    range_low = round(predicted - 1)
    range_high = round(predicted + 2)

    return {
        "range_low": max(range_low, 3),
        "range_high": max(range_high, range_low + 2)
    }
