# backend/scoring/skill_weights.py

SKILL_WEIGHTS = {
    "machine learning": 3,
    "nlp": 3,
    "data analysis": 2
}

def get_skill_weight(skill: str) -> int:
    return SKILL_WEIGHTS.get(skill, 1)
