import spacy
import os

try:
    nlp = spacy.load("en_core_web_sm")
except:
    import spacy.cli
    spacy.cli.download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")


def load_skills(filepath=os.path.join(os.path.dirname(__file__), "skills_list.txt")):

    if not os.path.exists(filepath):

        filepath = "skills_list.txt"

    skills = set()

    try:
        with open(filepath, "r", encoding="utf8") as f:

            for line in f:

                skill = line.strip().lower()

                if skill:
                    skills.add(skill)

    except:
        skills = {
            "python",
            "java",
            "sql",
            "machine learning",
            "nlp",
            "fastapi"
        }

    return skills


def extract_skills(text: str):

    skills_db = load_skills()

    doc = nlp(text.lower())

    found = set()

    for token in doc:

        if token.text in skills_db:

            found.add(token.text.title())

    text_lower = text.lower()

    for skill in skills_db:

        if " " in skill and skill in text_lower:

            found.add(skill.title())

    return list(found)


def calculate_ats_score(text: str, skills: list):

    base = 40.0

    length_score = min(30.0, len(text) / 50.0)

    skill_score = min(30.0, len(skills) * 3.0)

    total = base + length_score + skill_score

    return round(min(100.0, total), 2)

