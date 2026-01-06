import pandas as pd
import re
import emoji
from langdetect import detect, DetectorFactory
DetectorFactory.seed = 0  # ensures consistency

# Load your sentiment CSV
df = pd.read_csv(r"C:\Users\akulv\Documents\New_Project_Power_BI\TEXT analysis KPMG\youtube_comments_sentiment.csv")

# Remove emojis, links, mentions, non-English text
def clean_text_advanced(text):
    text = str(text)
    text = re.sub(r"http\S+", "", text)          # links
    text = re.sub(r"@\w+", "", text)             # mentions
    text = emoji.replace_emoji(text, replace='') # remove emojis
    text = re.sub(r"[^A-Za-z\s]", "", text)      # keep only alphabets
    text = text.lower().strip()
    return text

df["Clean_Comment"] = df["Comment"].apply(clean_text_advanced)

# Filter out non-English comments
def is_english(text):
    try:
        return detect(text) == "en"
    except:
        return False

df = df[df["Clean_Comment"].apply(is_english)]

print("✅ Cleaned + English-only comments retained:", len(df))
df.to_csv("youtube_comments_clean.csv", index=False)
