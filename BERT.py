import pandas as pd
from transformers import pipeline
from tqdm import tqdm

# ------------------------------------------------
# INPUT / OUTPUT PATHS
# ------------------------------------------------
INPUT_PATH = r"C:\Users\akulv\Documents\New_Project_Power_BI\TEXT_analysis_KPMG\youtube_comments_clean.csv"
OUTPUT_PATH = r"C:\Users\akulv\Documents\New_Project_Power_BI\TEXT_analysis_KPMG\youtube_comments_bert.csv"

# ------------------------------------------------
# LOAD DATA
# ------------------------------------------------
df = pd.read_csv(INPUT_PATH, encoding="utf-8")

# ------------------------------------------------
# LOAD BERT SENTIMENT MODEL
# ------------------------------------------------
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="nlptown/bert-base-multilingual-uncased-sentiment",
    device=-1  # CPU
)

# ------------------------------------------------
# RUN SENTIMENT INFERENCE
# ------------------------------------------------
bert_results = []

for text in tqdm(df["Clean_Comment"].astype(str), desc="Running BERT Sentiment"):
    try:
        label = sentiment_pipeline(text, truncation=True)[0]["label"]
        bert_results.append(label)
    except Exception:
        bert_results.append(None)

# ------------------------------------------------
# SAVE OUTPUT
# ------------------------------------------------
df_out = pd.DataFrame({
    "Clean_Comment": df["Clean_Comment"],
    "BERT_Sentiment": bert_results
})

df_out.to_csv(OUTPUT_PATH, index=False, encoding="utf-8")
print("✅ BERT sentiment saved →", OUTPUT_PATH)
