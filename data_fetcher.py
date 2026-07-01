# RESEARCHER/DATA EXTRACTOR

# You tell it a brand name and an app ID, it goes to Google Play, 
# grabs the most recent customer reviews, and hands them back to you as a neat table. 
# That table then gets passed to the sentiment analyser in the next file.

from google_play_scraper import reviews, Sort
import pandas as pd

def fetch_reviews(brand_name, app_id, count=150):
    
  #This is a docstring (documnetation string) that describes what the function does.
    """
    
    Fetch Google Play reviews for a given app.
    
    Parameters:
        brand_name: the human-readable brand name (e.g. "MECCA")
        app_id: the app's Google Play ID (e.g. "com.mecca.android")
        count: how many reviews to fetch (default 150)
    
    Returns:
        A pandas DataFrame with columns: brand, text, rating, date
    """
    result, _ = reviews(
        app_id,
        lang='en',
        country='au',
        sort=Sort.NEWEST,
        count=count
    )
    
    df = pd.DataFrame(result)

    # Keep only the columns we need
    df = df[['content', 'score', 'at']].copy()
    
    # Rename to cleaner column names
    df.columns = ['text', 'rating', 'date']
    
    # Add the brand name as a column
    df['brand'] = brand_name
    
    # Drop any rows where the review text is empty
    df = df.dropna(subset=['text'])
    df = df[df['text'].str.strip() != '']
    
    print(f"✓ Fetched {len(df)} reviews for {brand_name}") #the f means f-string — a way of embedding live values inside a string.
    return df


# ----- TEST BLOCK -----
# This only runs when you execute this file directly.
# It won't run when other files import this function.
if __name__ == "__main__":
    
    # Test with MECCA's app
    df = fetch_reviews(
        brand_name="MECCA",
        app_id="com.meccabrands.app",
        count=50
    )
    
    print(df.head())
    print(f"\nShape: {df.shape}")
    print(f"\nColumn names: {list(df.columns)}")
    print(f"\nSample review:\n{df['text'].iloc[0]}") #iloc means integer location 0 — it grabs the item at position 0 (first row) --> which is the most recent review.