from backend.scoring.skill_list import SKILLS


def extract_skills(text: str) -> set:
    found_skills = set()
    text = text.lower()

    for skill in SKILLS:
        if skill in text:
            found_skills.add(skill)

    return found_skills
