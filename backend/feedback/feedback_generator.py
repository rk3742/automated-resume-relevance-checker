def generate_feedback(missing_skills, verdict):
    keywords = []
    projects = []

    for skill in missing_skills:
        keywords.append(skill)

        projects.append(f"Build a hands-on project demonstrating {skill}")

    if verdict == "Low Fit":
        projects.append("Create an end-to-end resume–JD matching system using NLP")

    return {
        "keywords": keywords,
        "projects": projects
    }
