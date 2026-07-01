
# Displays the sentiment and data_fetcher files into one visual dashboard.

import streamlit as st
import pandas as pd
import plotly.express as px
from data_fetcher import fetch_reviews
from sentiment import analyse_reviews

# Page configuration — must be first Streamlit command
st.set_page_config(
    page_title="Brand Pulse",
    page_icon="📊",
    layout="wide"
)

# Cache the model so it only loads once
# Without this it would reload every time the user interacts with anything
@st.cache_resource
def load_model():
    from sentiment import sentiment_model
    return sentiment_model

load_model()

# ---- Header ----
st.title("Brand Pulse 📊")
st.markdown("*AI-powered brand sentiment analysis using real customer reviews*")
st.divider()

# ---- Sidebar ----
with st.sidebar:
    st.header("Settings")
    
    brand_name = st.text_input(
        "Brand name",
        value="MECCA",
        help="The brand name shown on your dashboard"
    )
    
    app_id = st.text_input(
        "Google Play App ID",
        value="com.meccabrands.app",
        help="Found in the Google Play URL after ?id="
    )
    
    review_count = st.slider(
        "Number of reviews to analyse",
        min_value=20,
        max_value=150,
        value=50,
        step=10
    )
    
    analyse_button = st.button("Analyse Brand ✨", type="primary")
    
    st.divider()
    st.caption("Built by Sami Winter · Brand Pulse")

# ---- Main content ----
if analyse_button:

    # Step 1: Fetch reviews
    with st.spinner(f"Fetching {review_count} reviews for {brand_name}..."):
        try:
            df = fetch_reviews(brand_name, app_id, count=review_count)
        except Exception as e:
            st.error(f"Could not fetch reviews. Check your App ID is correct. Error: {e}")
            st.stop()

    if len(df) == 0:
        st.warning("No reviews found. Try a different App ID.")
        st.stop()

    # Step 2: Run sentiment analysis
    with st.spinner("Running AI sentiment analysis..."):
        df = analyse_reviews(df)

    # Capitalise sentiment labels for display
    df["sentiment"] = df["sentiment"].str.capitalize()

    # ---- Metrics row ----
    st.subheader(f"Results for {brand_name}")
    
    total = len(df)
    positive = len(df[df["sentiment"] == "Positive"])
    negative = len(df[df["sentiment"] == "Negative"])
    neutral = len(df[df["sentiment"] == "Neutral"])
    positive_pct = round(positive / total * 100)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Reviews", total)
    col2.metric("Positive", f"{positive} ({positive_pct}%)")
    col3.metric("Negative", f"{negative} ({round(negative/total*100)}%)")
    col4.metric("Neutral", f"{neutral} ({round(neutral/total*100)}%)")

    st.divider()

    # ---- Charts ----
    chart_col1, chart_col2 = st.columns(2)

    colour_map = {
        "Positive": "#2ecc71",
        "Negative": "#e74c3c",
        "Neutral":  "#95a5a6"
    }

    with chart_col1:
        sentiment_counts = df["sentiment"].value_counts().reset_index()
        sentiment_counts.columns = ["Sentiment", "Count"]

        fig_pie = px.pie(
            sentiment_counts,
            values="Count",
            names="Sentiment",
            title="Sentiment breakdown",
            color="Sentiment",
            color_discrete_map=colour_map,
            hole=0.4
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    with chart_col2:
        rating_sentiment = df.groupby(
            ["rating", "sentiment"]
        ).size().reset_index(name="count")

        fig_bar = px.bar(
            rating_sentiment,
            x="rating",
            y="count",
            color="sentiment",
            title="Sentiment by star rating",
            color_discrete_map=colour_map,
            barmode="stack"
        )
        fig_bar.update_xaxes(title="Star Rating (1–5)")
        fig_bar.update_yaxes(title="Number of Reviews")
        st.plotly_chart(fig_bar, use_container_width=True)

    st.divider()

    # ---- Sample reviews by sentiment ----
    st.subheader("Sample reviews")
    tab_pos, tab_neg, tab_neu = st.tabs(["Positive ✓", "Negative ✗", "Neutral –"])

    for tab, label in [(tab_pos, "Positive"), (tab_neg, "Negative"), (tab_neu, "Neutral")]:
        with tab:
            filtered = df[df["sentiment"] == label].head(5)
            if len(filtered) == 0:
                st.write("No reviews found for this sentiment.")
            else:
                for _, row in filtered.iterrows():
                    st.markdown(f"> {row['text']}")
                    st.caption(
                        f"⭐ {row['rating']} stars · "
                        f"Confidence: {row['confidence']} · "
                        f"{str(row['date'])[:10]}"
                    )
                    st.divider()

    # ---- Raw data download ----
    with st.expander("View raw data"):
        st.dataframe(df)
        csv = df.to_csv(index=False)
        st.download_button(
            label="Download CSV",
            data=csv,
            file_name=f"{brand_name.lower()}_sentiment.csv",
            mime="text/csv"
        )

else:
    # Default state before the button is clicked
    st.info("👈 Enter a brand name and App ID in the sidebar, then click Analyse Brand.")
    
    st.markdown("""
    ### How it works
    1. Enter any brand's Google Play App ID in the sidebar
    2. Choose how many reviews to analyse
    3. Click **Analyse Brand** to run the AI
    4. Get an instant sentiment breakdown with charts and sample reviews
    
    ### Example App IDs to try
    | Brand | App ID |
    |-------|--------|
    | MECCA | `com.meccabrands.app` |
    | Canva | `com.canva.editor` |
    | Lululemon | `com.lululemon.shop` |
    | LSKD | `com.lskd.app` |
    """)