def generate_rewrite_suggestions(missing_skills):
    templates = {
        "nlp": [
            "Worked with Natural Language Processing (NLP) techniques such as tokenization, vectorization, and similarity analysis.",
            "Implemented NLP pipelines to process and analyze unstructured text data.",
            "Built NLP-based resume parsing and JD matching systems."
        ],
        "data analysis": [
            "Performed data analysis using Python, Pandas, and NumPy.",
            "Conducted exploratory data analysis (EDA) for business insights.",
            "Created dashboards and visualizations for data-driven decisions."
        ],
        "machine learning": [
            "Designed and trained machine learning models using Python.",
            "Built end-to-end ML pipelines from preprocessing to evaluation.",
            "Applied ML algorithms to real-world prediction problems."
        ]
    }

    suggestions = {}
    for skill in missing_skills:
        key = skill.lower()
        suggestions[skill] = templates.get(
            key,
            [f"Worked on projects involving {skill} aligned with job requirements."]
        )

    return suggestions
