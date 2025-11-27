def recommend_careers(features, education):
    # Dummy career DB: each with keywords
    careers_db = [
        {"name": "Software Engineer", "keywords": ["coding", "python", "technology", "software"], "score": 0},
        {"name": "Data Scientist", "keywords": ["data", "statistics", "python", "analytics"], "score": 0},
        {"name": "Biologist", "keywords": ["biology", "research", "lab"], "score": 0},
        {"name": "Teacher", "keywords": ["teaching", "education", "children"], "score": 0},
    ]
    # Simple score: overlapping keywords
    for career in careers_db:
        career['score'] = len(set(career['keywords']).intersection(features))
    # Filter by education or other simple logic (for demo)
    return sorted(careers_db, key=lambda x: x['score'], reverse=True)[:3]