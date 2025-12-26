from skills import SKILLS

def match_skills(text):
    text = text.lower()
    found = [skill for skill in SKILLS if skill in text]
    return found
