# ================================================================
# KPMG TEXT ANALYSIS: POST-MODELING DATA EXPORT PIPELINE (FINAL)
# ---------------------------------------------------------------
# Automatically finds the BERTopic model file or folder, loads it,
# and enriches data with:
#   ✅ Top keywords per comment
#   ✅ Topic-level summary with sample comments
#   ✅ Coverage and outlier metrics
#   ✅ Final CSVs for Power BI and documentation
# ================================================================

import pandas as pd
import os
from bertopic import BERTopic

# ✅ 1. Define paths (use raw strings or forward slashes)
output_dir = r"C:\Users\akulv\Documents\New_Project_Power_BI\TEXT_analysis_KPMG"
comments_path = os.path.join(output_dir, "youtube_comments_with_topics.csv")

print("📦 Checking paths...")

# ✅ 2. Verify dataset existence
if not os.path.exists(comments_path):
    raise FileNotFoundError(f"❌ Could not find CSV file: {comments_path}")

# ✅ 3. Auto-detect model file or folder
possible_models = [
    os.path.join(output_dir, "youtube_topic_model"),
    os.path.join(output_dir, "youtube_topic_model.zip"),
]

model_path = None
for path in possible_models:
    if os.path.exists(path):
        model_path = path
        break

# Try any file containing "topic_model" if not found
if not model_path:
    for f in os.listdir(output_dir):
        if "topic_model" in f.lower():
            model_path = os.path.join(output_dir, f)
            break

if not model_path:
    raise FileNotFoundError(f"❌ Could not find any BERTopic model in {output_dir}")

# ✅ 4. Normalize model path and load BERTopic model
model_path = os.path.normpath(model_path)
print(f"🧠 Loading BERTopic model from: {model_path}")

topic_model = BERTopic.load(model_path)  # ✅ removed 'local=True'

# ✅ 5. Load comments dataset
df = pd.read_csv(comments_path, encoding="utf-8")

# Verify required columns
if "Topic" not in df.columns:
    raise KeyError("❌ CSV missing 'Topic' column. Ensure you ran the training script first.")
if "Clean_Comment" not in df.columns:
    raise KeyError("❌ CSV missing 'Clean_Comment' column.")

# ✅ 6. Add top keywords per topic
print("🧩 Adding top keywords per topic...")
def get_keywords(topic_id):
    if topic_id == -1:
        return "Outlier"
    words = topic_model.get_topic(topic_id)
    if not words:
        return ""
    return ", ".join([w for w, _ in words[:5]])  # top 5 keywords

df["Top_Keywords"] = df["Topic"].apply(get_keywords)

# ✅ 7. Create topic-level summary
print("📊 Creating topic-level summary report...")
topic_info = topic_model.get_topic_info()
topic_info["Sample_Comments"] = topic_info["Topic"].apply(
    lambda t: " | ".join(df[df["Topic"] == t]["Clean_Comment"].head(3)) if t != -1 else ""
)

# ✅ 8. Compute key metrics
coverage = 100 * (df[df["Topic"] != -1].shape[0] / len(df))
outliers = 100 * (df[df["Topic"] == -1].shape[0] / len(df))
print(f"📈 Topic Coverage: {coverage:.2f}% | Outliers: {outliers:.2f}%")

# ✅ 9. Save enriched outputs
final_comments_file = os.path.join(output_dir, "youtube_comments_final_enriched.csv")
topic_report_file = os.path.join(output_dir, "topic_analysis_report.csv")

df.to_csv(final_comments_file, index=False, encoding="utf-8")
topic_info.to_csv(topic_report_file, index=False, encoding="utf-8")

print("✅ Files saved successfully:")
print(f"   • Enriched Comments → {final_comments_file}")
print(f"   • Topic Summary → {topic_report_file}")
print(f"\n📊 Coverage: {coverage:.2f}% | Outliers: {outliers:.2f}%")

# ✅ 10. Print top topics with example comments
print("\n🧠 Top 5 Topics with Example Comments:")
for topic_id in topic_info.head(5)["Topic"]:
    if topic_id == -1:
        continue
    topic_keywords = get_keywords(topic_id)
    sample_comments = df[df["Topic"] == topic_id]["Clean_Comment"].head(2).tolist()
    print(f"\n🗂 Topic {topic_id} → {topic_keywords}")
    for comment in sample_comments:
        print(f"   💬 {comment[:120]}{'...' if len(comment) > 120 else ''}")
