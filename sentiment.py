# CLASSIFIER
# Goes through every single row in that column, feed the text into an AI model, and get back a label — 
# Positive, Negative, or Neutral — plus a confidence score showing how sure the model is.

from transformers import pipeline
import pandas as pd

# Load the model once at the top level
# This downloads ~250MB the first time — totally normal, just wait
print("Loading sentiment model...")
sentiment_model = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment-latest"
)
print("✓ Model loaded")


def classify_sentiment(text):
    """
    Classify a single piece of text as Positive, Negative, or Neutral.
    
    Parameters:
        text: a string (one review)
    
    Returns:
        A dictionary with 'sentiment' and 'confidence' keys
    """
    # Truncate to 512 characters — the model has a length limit
    truncated = str(text)[:512]
    
    result = sentiment_model(truncated)[0]
    
    # The model returns raw labels like LABEL_0, LABEL_1, LABEL_2
    # We map these to human-readable names
    
    label_map = {
        "LABEL_0": "Negative",
        "LABEL_1": "Neutral",
        "LABEL_2": "Positive"
    }
    
    return {
        "sentiment": label_map.get(result["label"], result["label"]),
        "confidence": round(result["score"], 3)
    }


def analyse_reviews(df):
    """
    Run sentiment analysis on every review in a DataFrame.
    Adds 'sentiment' and 'confidence' columns.
    
    Parameters:
        df: a DataFrame with a 'text' column
    
    Returns:
        The same DataFrame with two new columns added
    """
    print(f"Analysing {len(df)} reviews...")
    
    # Apply classify_sentiment to every row in the text column
    results = df["text"].apply(
        lambda text: pd.Series(classify_sentiment(text))
    )
    
    # Join the results back onto the original DataFrame
    df = pd.concat([df, results], axis=1)
    
    print("✓ Sentiment analysis complete")
    return df


# ----- TEST BLOCK -----
if __name__ == "__main__":
    
    # Import and run the data fetcher first
    from data_fetcher import fetch_reviews
    
    # Fetch a small batch so the test runs quickly
    df = fetch_reviews(
        brand_name="MECCA",
        app_id="com.meccabrands.app",
        count=20
    )
    
    # Run sentiment analysis
    df = analyse_reviews(df)
    
    # Show results
    print("\n--- Results ---")
    print(df[["text", "rating", "sentiment", "confidence"]].head(10))
    
    print("\n--- Sentiment breakdown ---")
    print(df["sentiment"].value_counts())