'''import pandas as pd
from bertopic import BERTopic
import umap
import hdbscan
import os

# ✅ 1. Load your CSV safely (handles spaces and encoding issues)
csv_path = "C:/Users/akulv/Documents/New_Project_Power_BI/TEXT_analysis_KPMG/youtube_comments_clean.csv"

# Check if the file exists before loading
if not os.path.exists(csv_path):
    raise FileNotFoundError(f"❌ CSV file not found at: {csv_path}")

# Load the dataset
df = pd.read_csv(csv_path, encoding="utf-8")

# ✅ 2. Clean up null or empty rows
if "Clean_Comment" not in df.columns:
    raise KeyError("❌ The CSV file must have a column named 'Clean_Comment'.")

df = df.dropna(subset=["Clean_Comment"])
df = df[df["Clean_Comment"].astype(str).str.strip() != ""]
print(f"✅ Loaded cleaned comments: {len(df)}")

# ✅ 3. Check dataset size
n_docs = len(df)
if n_docs == 0:
    raise ValueError("❌ No comments found in the CSV file!")

# ✅ 4. Configure UMAP (adaptive to dataset size)
n_neighbors = min(15, max(2, n_docs // 10))
umap_model = umap.UMAP(
    n_neighbors=n_neighbors,
    n_components=5,
    min_dist=0.1,
    metric="cosine",
    random_state=42,
)

# ✅ 5. Configure HDBSCAN for flexible topic grouping — FIXED HERE 👇
min_cluster_size = max(2, min(15, n_docs // 5))
hdbscan_model = hdbscan.HDBSCAN(
    min_cluster_size=min_cluster_size,
    min_samples=1,
    metric="euclidean",
    cluster_selection_method="eom",
    prediction_data=True,   # ✅ This line fixes the AttributeError
)

# ✅ 6. Initialize BERTopic
topic_model = BERTopic(
    language="english",
    calculate_probabilities=True,  # Keep True if you want probability columns
    verbose=True,
    umap_model=umap_model,
    hdbscan_model=hdbscan_model,
)

# ✅ 7. Train model on your comments
print("🚀 Training BERTopic model...")
topics, probs = topic_model.fit_transform(df["Clean_Comment"])
df["Topic"] = topics

# ✅ 8. Show topic info
topic_info = topic_model.get_topic_info()
print("📊 Top 10 Topics:")
print(topic_info.head(10))

# ✅ 9. Save model and topic data
output_dir = "C:/Users/akulv/Documents/New_Project_Power_BI/TEXT_analysis_KPMG"
os.makedirs(output_dir, exist_ok=True)

topic_model.save(os.path.join(output_dir, "youtube_topic_model"))
df.to_csv(os.path.join(output_dir, "youtube_comments_with_topics.csv"), index=False, encoding="utf-8")
topic_info.to_csv(os.path.join(output_dir, "youtube_topic_summary.csv"), index=False, encoding="utf-8")

print("✅ Results saved successfully!")

# ✅ 10. Optional visualization (requires >10 comments)
if n_docs > 10:
    try:
        fig1 = topic_model.visualize_topics()
        fig1.show()

        fig2 = topic_model.visualize_hierarchy()
        fig2.show()
    except Exception as e:
        print("⚠️ Visualization skipped:", e)
else:
    print("⚠️ Not enough comments for visualization.")
# ✅ 11. Optional: Display sample comments per topic
for topic_num in topic_info["Topic"].unique():
    if topic_num == -1:
        continue  # Skip outliers
    sample_comments = df[df["Topic"] == topic_num]["Clean_Comment"].head(3).tolist()
    print(f"\n📝 Sample comments for Topic {topic_num}:")
    for comment in sample_comments:
        print(f"- {comment}")'''

# ================================================================
# KPMG TEXT ANALYSIS: BERTopic MODELING + VISUALIZATION (FINAL FIX)
# ---------------------------------------------------------------
# Fixed to open interactive visualizations directly in your browser
# (No localhost or blocked connections needed)
# ================================================================

import pandas as pd
from bertopic import BERTopic
import umap
import hdbscan
import os
import webbrowser

# ================================================================
# ✅ 1. Load dataset safely
# ================================================================
csv_path = r"C:\Users\akulv\Documents\New_Project_Power_BI\TEXT_analysis_KPMG\youtube_comments_clean.csv"

if not os.path.exists(csv_path):
    raise FileNotFoundError(f"❌ CSV file not found at: {csv_path}")

df = pd.read_csv(csv_path, encoding="utf-8")

# Check for required column
if "Clean_Comment" not in df.columns:
    raise KeyError("❌ The CSV file must contain a 'Clean_Comment' column.")

# Remove null or empty rows 
df = df.dropna(subset=["Clean_Comment"])
df = df[df["Clean_Comment"].astype(str).str.strip() != ""]
print(f"✅ Loaded cleaned comments: {len(df)}")

# ================================================================
# ✅ 2. Configure UMAP and HDBSCAN dynamically
# ================================================================
n_docs = len(df)
if n_docs == 0:
    raise ValueError("❌ No comments found in the CSV file!")

n_neighbors = min(15, max(2, n_docs // 10))
umap_model = umap.UMAP(
    n_neighbors=n_neighbors,
    n_components=5,
    min_dist=0.1,
    metric="cosine",
    random_state=42,
)

min_cluster_size = max(2, min(15, n_docs // 5))
hdbscan_model = hdbscan.HDBSCAN(
    min_cluster_size=min_cluster_size,
    min_samples=1,
    metric="euclidean",
    cluster_selection_method="eom",
    prediction_data=True,
)

# ================================================================
# ✅ 3. Initialize BERTopic
# ================================================================
topic_model = BERTopic(
    language="english",
    calculate_probabilities=True,
    verbose=True,
    umap_model=umap_model,
    hdbscan_model=hdbscan_model,
)

# ================================================================
# ✅ 4. Train the model
# ================================================================
print("🚀 Training BERTopic model...")
topics, probs = topic_model.fit_transform(df["Clean_Comment"])
df["Topic"] = topics

# ================================================================
# ✅ 5. Summarize topics
# ================================================================
topic_info = topic_model.get_topic_info()
print("📊 Top 10 Topics:")
print(topic_info.head(10)) 

# ================================================================
# ✅ 6. Save model and outputs
# ================================================================
output_dir = r"C:\Users\akulv\Documents\New_Project_Power_BI\TEXT_analysis_KPMG"
os.makedirs(output_dir, exist_ok=True)

topic_model.save(os.path.join(output_dir, "youtube_topic_model"))
df.to_csv(os.path.join(output_dir, "youtube_comments_with_topics.csv"), index=False, encoding="utf-8")
topic_info.to_csv(os.path.join(output_dir, "youtube_topic_summary.csv"), index=False, encoding="utf-8")

print("✅ Results saved successfully!")  

# ================================================================
# ✅ 7. Generate and open interactive visualizations
# ================================================================
if n_docs > 10:
    try:
        print("📈 Generating interactive visualizations...")

        # --- Visualization 1: Topic Overview ---
        fig_overview = topic_model.visualize_topics()
        overview_path = os.path.join(output_dir, "topic_overview.html")
        fig_overview.write_html(overview_path)
        print(f"🗂 Saved → {overview_path}")

        # --- Visualization 2: Topic Hierarchy ---
        fig_hierarchy = topic_model.visualize_hierarchy()
        hierarchy_path = os.path.join(output_dir, "topic_hierarchy.html")
        fig_hierarchy.write_html(hierarchy_path)
        print(f"🌳 Saved → {hierarchy_path}")

        # --- Visualization 3: Topic Similarity Heatmap ---
        fig_heatmap = topic_model.visualize_heatmap()
        heatmap_path = os.path.join(output_dir, "topic_similarity_heatmap.html")
        fig_heatmap.write_html(heatmap_path)
        print(f"🔥 Saved → {heatmap_path}")

        # ✅ Automatically open them in your default browser
        print("\n🌐 Opening visualizations in your browser...")
        webbrowser.open(overview_path)
        webbrowser.open(hierarchy_path)
        webbrowser.open(heatmap_path)

    except Exception as e:
        print("⚠️ Visualization skipped due to error:", e)
else:
    print("⚠️ Not enough comments for visualization.")

# ================================================================
# ✅ 8. Print sample comments per topic
# ================================================================
for topic_num in topic_info["Topic"].unique():
    if topic_num == -1:
        continue  # Skip outliers
    sample_comments = df[df["Topic"] == topic_num]["Clean_Comment"].head(3).tolist()
    print(f"\n📝 Sample comments for Topic {topic_num}:")
    for comment in sample_comments:
        print(f"- {comment}")
