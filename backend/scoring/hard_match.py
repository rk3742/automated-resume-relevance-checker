from backend.scoring.skill_weights import get_skill_weight


def hard_skill_match(resume_skills: set, jd_skills: set) -> dict:
    matched = resume_skills & jd_skills
    missing = jd_skills - resume_skills

    total_weight = sum(get_skill_weight(skill) for skill in jd_skills)
    matched_weight = sum(get_skill_weight(skill) for skill in matched)

    score = round((matched_weight / total_weight) * 100, 2) if total_weight else 0.0

    return {
        "matched": list(matched),
        "missing": list(missing),
        "score": score
    }
