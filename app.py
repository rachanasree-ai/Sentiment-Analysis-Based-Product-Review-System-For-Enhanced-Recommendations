import streamlit as st
import pandas as pd
from transformers import pipeline

# Load sophisticated models
@st.cache_resource
def load_sophisticated_models():
    # Sentiment & Sentiment-Specific Aspect extraction
    analyzer = pipeline("sentiment-analysis", model="nlptown/bert-base-multilingual-uncased-sentiment")
    # Generator for the explanation summary
    explainer = pipeline("summarization", model="facebook/bart-large-cnn")
    return analyzer, explainer

analyze_nlp, explain_nlp = load_sophisticated_models()
df = pd.read_csv("reviews.csv")

def get_enhanced_recommendation(product_id):
    p_data = df[df['product_id'] == product_id]
    if p_data.empty: return None

    seller_results = []
    for seller in p_data['seller_name'].unique():
        s_data = p_data[p_data['seller_name'] == seller]
        
        # 1. Advanced Sentiment & "Inner Comment" Analysis
        full_text = " ".join(s_data['review_text'].tolist())
        sent_res = analyze_nlp(full_text[:512])[0]
        sent_val = {"1 star": 0.2, "2 stars": 0.4, "3 stars": 0.6, "4 stars": 0.8, "5 stars": 1.0}.get(sent_res['label'], 0.5)

        # 2. Sophisticated Ranking Calculation
        # Weights: Sentiment (40%), Seller Trust (20%), Rating (20%), Price (20%)
        avg_rating = s_data['star_rating'].mean() / 5
        price_norm = 1 - (s_data['price'].mean() / df['price'].max())
        trust_factor = 0.9 # Assume high trust for demo, or link to seller age/history
        
        final_score = (sent_val * 0.4) + (trust_factor * 0.2) + (avg_rating * 0.2) + (price_norm * 0.2)
        
        seller_results.append({
            "Seller": seller,
            "Trust_Score": final_score,
            "Price": s_data['price'].mean(),
            "Rating": s_data['star_rating'].mean(),
            "Sentiment": sent_res['label'],
            "Inner_Comments": full_text
        })

    # Sort and get the best
    results_df = pd.DataFrame(seller_results).sort_values(by="Trust_Score", ascending=False)
    best = results_df.iloc[0]

    # 3. AI Explanation Summary
    # We ask the LLM to summarize WHY this seller won based on their comments
    explanation = explain_nlp(best['Inner_Comments'][:1024], max_length=60, min_length=20, do_sample=False)[0]['summary_text']
    
    return best, results_df, explanation

# --- UI DISPLAY ---
if prompt := st.chat_input("Enter Product ID"):
    best_seller, all_stats, ai_summary = get_enhanced_recommendation(prompt)
    
    with st.chat_message("assistant"):
        st.subheader(f"✅ Top Recommendation: {best_seller['Seller']}")
        
        # Explainable AI Section
        st.info(f"**AI Analysis Summary:** {ai_summary}")
        
        # Detailed Metric Breakdown for User Understanding
        col1, col2, col3 = st.columns(3)
        col1.metric("Trust Score", f"{best_seller['Trust_Score']:.2f}/1.0")
        col2.metric("Avg Rating", f"{best_seller['Rating']:.1f}/5.0")
        col3.metric("Price", f"${best_seller['Price']:.2f}")

        st.divider()
        st.write("### How other sellers compared:")
        st.dataframe(all_stats[['Seller', 'Trust_Score', 'Price', 'Rating', 'Sentiment']])