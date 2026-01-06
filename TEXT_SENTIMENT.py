import pandas as pd
from textblob import TextBlob
import re

# ---------- Load Comments ----------
df = pd.read_csv(r"C:\Users\akulv\Documents\New_Project_Power_BI\TEXT_analysis_KPMG\youtube_comments.csv") 
print("✅ Comments loaded from YOUTUBE_comments.csv")

# ---------- Clean Text ----------
def clean_text(text):
    text = re.sub(r"http\S+", "", str(text))     # remove links
    text = re.sub(r"@\w+", "", text)             # remove @mentions
    text = re.sub(r"[^A-Za-z\s]", "", text)      # keep only letters
    text = text.lower().strip()                  # lowercase + trim
    return text

df["Clean_Comment"] = df["Comment"].apply(clean_text)

# ---------- Sentiment ----------
def get_sentiment(text):
    blob = TextBlob(text)
    return blob.sentiment.polarity  # -1 = negative, +1 = positive

df["Sentiment_Score"] = df["Clean_Comment"].apply(get_sentiment)

def label_sentiment(score):
    if score > 0.05:
        return "Positive"
    elif score < -0.05:
        return "Negative"
    else:
        return "Neutral"

df["Sentiment_Label"] = df["Sentiment_Score"].apply(label_sentiment)

# ---------- Preview ----------
print(df[["Comment", "Sentiment_Score", "Sentiment_Label"]].head(10))

# ---------- Save ----------
df.to_csv("youtube_comments_sentiment.csv", index=False)
print("✅ Sentiment analysis saved to youtube_comments_sentiment.csv")
