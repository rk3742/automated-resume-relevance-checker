def split_sections(text: str) -> dict:
    sections = {
        "experience": "",
        "projects": "",
        "skills": ""
    }

    current = None

    for line in text.split("\n"):
        l = line.lower()

        if "experience" in l:
            current = "experience"
        elif "project" in l:
            current = "projects"
        elif "skill" in l:
            current = "skills"

        if current:
            sections[current] += line + " "

    return sections
