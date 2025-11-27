import re

def extract_features(interests, skills):
    # Basic NLP: extract keywords (simulate with splitting on space/comma/period)
    interests_keywords = re.findall(r'\w+', interests.lower())
    skills_keywords = re.findall(r'\w+', skills.lower())
    features = list(set(interests_keywords + skills_keywords))
    return features