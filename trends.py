def add_market_trends(recommendations):
    # Dummy market trends
    market_trends = {
        "Software Engineer": "Growing",
        "Data Scientist": "Growing Fast",
        "Biologist": "Stable",
        "Teacher": "Stable",
    }
    for rec in recommendations:
        rec['trend'] = market_trends.get(rec['name'], "Unknown")
    return recommendations