import streamlit as st
from textblob import TextBlob

# =============================
# SENTIMENT FUNCTION
# =============================

def get_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    return 1 if polarity > 0 else 0

# =============================
# ANALYSIS FUNCTION
# =============================

def analyze_reviews(reviews):
    pros, cons = [], []
    sentiments = []

    for review in reviews:
        sentiment = get_sentiment(review)
        sentiments.append(sentiment)

        if sentiment == 1:
            pros.append(review)
        else:
            cons.append(review)

    final_score = sum(sentiments) / len(sentiments)

    rating = round(final_score * 5, 1)
    confidence = round(final_score * 100, 1)

    decision = "BUY ✅" if final_score >= 0.6 else "NOT BUY ❌"

    return decision, rating, confidence, pros, cons

# =============================
# UI
# =============================

st.set_page_config(page_title="Smart Product Advisor", layout="centered")

st.title("🛒 Smart Product Advisor")
st.markdown("### Simple Sentiment Analysis System")

reviews_input = st.text_area("✍ Enter Reviews (one per line):", height=200)

if st.button("🚀 Analyze Product"):

    reviews = [r.strip() for r in reviews_input.split("\n") if r.strip()]

    if not reviews:
        st.warning("Please enter reviews")
    else:
        decision, rating, confidence, pros, cons = analyze_reviews(reviews)

        st.markdown("---")
        st.subheader("📊 Result")

        st.write(f"⭐ Rating: {rating}/5")
        st.write(f"📈 Confidence: {confidence}%")

        if "BUY" in decision:
            st.success(decision)
        else:
            st.error(decision)

        st.markdown("---")

        st.subheader("✅ Pros")
        for p in pros:
            st.write("✔", p)

        st.subheader("❌ Cons")
        for c in cons:
            st.write("✘", c)

# =============================
# INSTALL
# =============================
# pip install streamlit textblob

# =============================
# RUN
# =============================
# streamlit run app.py