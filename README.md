# Brand Pulse 📊
### AI-powered brand sentiment analysis using real customer reviews

[Live Demo](https://samistar-brand-pulse.streamlit.app) · 

---

## What it does

Brand Pulse fetches real customer reviews from Google Play and uses 
AI to classify each one as Positive, Negative, or Neutral — giving 
marketing teams an instant read on brand perception without manually 
reading thousands of reviews.

## The problem it solves

Marketing and product teams need to understand how customers feel 
about their brand at scale. Reading reviews manually doesn't scale. 
Brand Pulse automates sentiment classification and surfaces patterns 
instantly through an interactive dashboard.

## Demo

> Enter any brand's Google Play App ID → get an instant AI-powered 
> sentiment breakdown with charts, sample reviews, and a CSV export.

**Example brands to try:**
| Brand | App ID |
|-------|--------|
| MECCA | `com.meccabrands.app` |
| Canva | `com.canva.editor` |
| Lululemon | `com.lululemon.shop` |
| LSKD | `com.lskd.app` |

## How it works

1. **Data** — Fetches the most recent Google Play reviews for any 
   app using `google-play-scraper`
2. **AI** — Classifies each review using Cardiff NLP's 
   `twitter-roberta-base-sentiment-latest` model, fine-tuned on 
   social media text for accurate informal language classification
3. **Dashboard** — Displays results in an interactive Streamlit app 
   with sentiment breakdown charts, star rating analysis, and 
   filterable sample reviews

## Tech stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| google-play-scraper | Review data fetching |
| HuggingFace Transformers | Pre-trained NLP sentiment model |
| Pandas | Data manipulation |
| Plotly | Interactive charts |
| Streamlit | Web app framework and deployment |

## Setup

```bash
# Clone the repo
git clone https://github.com/samistar1808-cyber/brand-pulse.git
cd brand-pulse

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

## What I'd build next

- **Time series tracking** — monitor whether sentiment is improving 
  or declining after a campaign
- **Competitor comparison** — analyse two brands side by side
- **AI-generated insight summaries** — use an LLM to write a 
  plain-English report from the sentiment data
- **Multi-platform data** — add App Store and Reddit data sources
- **Automated alerts** — notify a team when negative sentiment 
  spikes above a threshold

## About

Built by Sami Winter — 
second-year AI + Commerce student at Macquarie University, 
building tools that bridge data, AI and business thinking.