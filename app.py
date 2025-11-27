import streamlit as st
from nlp.parse_interests import extract_features
from models.decision_tree import recommend_careers
from utils.trends import add_market_trends

st.title("AI-Powered Career Counselor")
st.write("Get personalized career recommendations based on your interests, skills, and market trends.")

with st.form("profile"):
    interests = st.text_area("Describe your interests:")
    skills = st.text_area("List your strengths and skills:")
    education = st.selectbox("Education level:", ["High School", "College"])
    submitted = st.form_submit_button("Get Career Suggestions")

if submitted:
    features = extract_features(interests, skills)
    recommendations = recommend_careers(features, education)
    recommendations = add_market_trends(recommendations)
    
    st.write("### Top Career Recommendations")
    for career in recommendations:
        st.write(f"**{career['name']}**")
        st.write(f"Match Score: {career['score']}")
        st.write(f"Market Trend: {career['trend']}")
        st.write("---")