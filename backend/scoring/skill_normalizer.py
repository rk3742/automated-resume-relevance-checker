# backend/scoring/skill_normalizer.py

SKILL_MAP = {
    "machine learning": [
        "ml",
        "deep learning",
        "supervised learning",
        "unsupervised learning",
        "model training"
    ],
    "nlp": [
        "natural language processing",
        "text mining",
        "text classification",
        "bert",
        "transformers"
    ],
    "data analysis": [
        "pandas",
        "numpy",
        "matplotlib",
        "seaborn",
        "eda",
        "data visualization"
    ]
}


def normalize_skills(skills: list) -> set:
    """
    Expands detected skills into canonical skills.
    """
    skills = set(skill.lower() for skill in skills)
    normalized = set(skills)

    for canonical, variants in SKILL_MAP.items():
        for v in variants:
            if v in skills:
                normalized.add(canonical)

    return normalized
