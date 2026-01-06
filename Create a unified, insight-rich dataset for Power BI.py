# ================================================================
# 🌐 KPMG TEXT INTELLIGENCE PIPELINE — EXECUTIVE VERSION (v3)
# ---------------------------------------------------------------
# Builds a Power BI–ready dataset combining:
#   ✅ Cleaned YouTube Comments
#   ✅ Topic Modeling (BERTopic)
#   ✅ Top Keywords per Comment
#   ✅ BERT Sentiment Classification
#   ✅ Interactive Insight Visuals with Annotations
# ================================================================'''

import pandas as pd
import os
import plotly.express as px
import webbrowser, pathlib

# ------------------------------------------------
# 1️⃣ DEFINE INPUT PATHS
# ------------------------------------------------
BASE_DIR = r"C:\Users\akulv\Documents\New_Project_Power_BI\TEXT_analysis_KPMG"

FILES = {
    "CLEAN": os.path.join(BASE_DIR, "youtube_comments_clean.csv"),
    "TOPICS": os.path.join(BASE_DIR, "youtube_comments_with_topics.csv"),
    "ENRICHED": os.path.join(BASE_DIR, "youtube_comments_final_enriched.csv"),
    "BERT": os.path.join(BASE_DIR, "youtube_comments_bert.csv"),
}

print("📦 Loading input datasets...")
for name, path in FILES.items():
    if os.path.exists(path):
        print(f"✅ {name}: {os.path.basename(path)}")
    else:
        print(f"⚠️ Missing file → {path}")

# ------------------------------------------------
# 2️⃣ LOAD DATASETS SAFELY
# ------------------------------------------------
df_clean = pd.read_csv(FILES["CLEAN"], encoding="utf-8")
df_topics = pd.read_csv(FILES["TOPICS"], encoding="utf-8")
df_enriched = pd.read_csv(FILES["ENRICHED"], encoding="utf-8")
df_bert = pd.read_csv(FILES["BERT"], encoding="utf-8")

# ------------------------------------------------
# 3️⃣ STANDARDIZE BERT FILE COLUMNS
# ------------------------------------------------
df_bert.columns = [c.strip().lower() for c in df_bert.columns]

if "clean_comment" not in df_bert.columns:
    for col in df_bert.columns:
        if "comment" in col:
            df_bert.rename(columns={col: "clean_comment"}, inplace=True)
            break

if "bert_result" not in df_bert.columns:
    for col in df_bert.columns:
        if "label" in col or "result" in col:
            df_bert.rename(columns={col: "bert_result"}, inplace=True)
            break

df_bert.rename(columns={"bert_result": "BERT_Sentiment"}, inplace=True)

# ------------------------------------------------
# 4️⃣ MERGE ALL DATASETS INTO ONE UNIFIED TABLE
# ------------------------------------------------
df = df_clean.copy()
df = df.merge(df_topics[["Clean_Comment", "Topic"]], on="Clean_Comment", how="left")
df = df.merge(df_enriched[["Clean_Comment", "Top_Keywords"]], on="Clean_Comment", how="left")
df = df.merge(
    df_bert[["clean_comment", "bert_sentiment"]],
    left_on="Clean_Comment",
    right_on="clean_comment",
    how="left"
)

df.rename(columns={"bert_sentiment": "BERT_Sentiment"}, inplace=True)

df.drop(columns=["clean_comment"], inplace=True, errors="ignore")

# ------------------------------------------------
# 5️⃣ CLEAN BERT SENTIMENT DATA
# ------------------------------------------------
df["BERT_Sentiment"] = (
    df["BERT_Sentiment"]
    .astype(str)
    .str.replace("label_", "")
    .str.strip()
)

sentiment_categories = sorted(df["BERT_Sentiment"].dropna().unique().tolist())
if "Not Available" not in sentiment_categories:
    sentiment_categories.append("Not Available")

df["BERT_Sentiment"] = pd.Categorical(df["BERT_Sentiment"], categories=sentiment_categories)
df["BERT_Sentiment"] = df["BERT_Sentiment"].fillna("Not Available")

# ------------------------------------------------
# 6️⃣ ADD SENTIMENT SCORE (1–5 SCALE)
# ------------------------------------------------
sentiment_map = {
    "1": 1, "2": 2, "3": 3, "4": 4, "5": 5,
    "negative": 1, "somewhat negative": 2, "neutral": 3,
    "somewhat positive": 4, "positive": 5,
    "Not Available": 0
}
df["Sentiment_Score"] = df["BERT_Sentiment"].map(sentiment_map).fillna(0)

# ------------------------------------------------
# 7️⃣ SAVE UNIFIED DATASET
# ------------------------------------------------
FINAL_PATH = os.path.join(BASE_DIR, "KPMG_Final_Insight_Dataset.csv")
df.to_csv(FINAL_PATH, index=False, encoding="utf-8")
print(f"✅ Unified Power BI Dataset Created → {FINAL_PATH}")

# ------------------------------------------------
# 8️⃣ INTERACTIVE VISUALIZATIONS
# ------------------------------------------------
viz_dir = os.path.join(BASE_DIR, "visualizations")
os.makedirs(viz_dir, exist_ok=True)

def save_and_open(fig, name, insight_text):
    """Save Plotly figure with executive insight & open offline."""
    html_path = os.path.join(viz_dir, f"{name}.html")
    fig.add_annotation(
        text=f"💡 Insight: {insight_text}",
        showarrow=False,
        xref="paper", yref="paper",
        x=0, y=-0.25, font=dict(size=12, color="gray")
    )
    fig.write_html(html_path, include_plotlyjs="cdn")
    webbrowser.open(pathlib.Path(html_path).as_uri())
    print(f"💾 Saved visualization → {html_path}")

# --- Sentiment Distribution (Bar Chart) ---
sentiment_counts = (
    df["BERT_Sentiment"]
    .value_counts()
    .sort_index()
    .reset_index()
)
sentiment_counts.columns = ["Sentiment", "Count"]

fig1 = px.bar(
    sentiment_counts,
    x="Sentiment",
    y="Count",
    text="Count",
    color="Sentiment",
    color_discrete_sequence=px.colors.qualitative.Safe,
    title="Sentiment Distribution Across YouTube Comments (BERT Model)"
)
fig1.update_traces(texttemplate="%{text}", textposition="outside")
fig1.update_layout(
    xaxis_title="Sentiment Category",
    yaxis_title="Number of Comments",
    showlegend=False,
    template="plotly_white"
)
fig1.add_annotation(
    text="ℹ️ 'Not Available' indicates comments where the BERT model couldn’t determine a clear sentiment (originally NaN).",
    showarrow=False, xref="paper", yref="paper", x=0, y=-0.18,
    font=dict(size=11, color="gray")
)
save_and_open(fig1, "Sentiment_Distribution",
              "Displays how audience emotions are distributed. Identifies whether overall tone is positive, neutral, or critical.")

# --- Sentiment Trajectory (Line Chart) ---
df_reset = df.reset_index().rename(columns={"index": "Comment_Index"})
fig2 = px.line(
    df_reset,
    x="Comment_Index",
    y="Sentiment_Score",
    title="Sentiment Flow Across Comment Timeline",
    markers=True,
    color_discrete_sequence=["#0a9396"]
)
fig2.update_layout(
    xaxis_title="Comment Index (Chronological)",
    yaxis_title="Sentiment Score (1 = Negative → 5 = Positive)",
    template="plotly_white"
)
save_and_open(fig2, "Sentiment_Trajectory",
              "Tracks emotional progression across all comments. Useful to detect surges in positivity or negative spikes over time.")

# --- Topic vs Sentiment (Scatter Plot) ---
if "Topic" in df.columns:
    fig3 = px.scatter(
        df,
        x="Topic",
        y="Sentiment_Score",
        color="BERT_Sentiment",
        hover_data=["Top_Keywords", "Clean_Comment"],
        size_max=8,
        title="Sentiment Variation by Topic Cluster",
        color_discrete_sequence=px.colors.diverging.Portland
    )
    fig3.update_layout(
        xaxis_title="Topic Cluster",
        yaxis_title="Sentiment Score",
        template="plotly_white"
    )
    save_and_open(fig3, "Topic_vs_Sentiment",
                  "Shows emotional intensity across detected discussion themes. Reveals which topics drive positive or negative engagement.")

print("\n🚀 All visuals saved & ready for Power BI integration.")