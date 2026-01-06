import pandas as pd
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk

# ---------- Load your cleaned comments ----------
df = pd.read_csv(r"C:\Users\akulv\Documents\New_Project_Power_BI\TEXT analysis KPMG\youtube_comments_clean.csv")
print("✅ Loaded cleaned comments:", len(df))

# ---------- Download and Initialize VADER ----------
nltk.download('vader_lexicon')
sid = SentimentIntensityAnalyzer()

# ---------- Apply Sentiment ----------
df["VADER_Score"] = df["Clean_Comment"].apply(lambda x: sid.polarity_scores(x)["compound"])

def label_vader(score):
    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"

df["VADER_Label"] = df["VADER_Score"].apply(label_vader)

# ---------- Preview ----------
print(df[["Clean_Comment", "VADER_Score", "VADER_Label"]].head(10))

# ---------- Save ----------
df.to_csv("youtube_comments_vader.csv", index=False)
print("✅ VADER Sentiment saved to youtube_comments_vader.csv")
