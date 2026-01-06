# CRED-Narrative-Intelligence-Dashboard
This project presents an end-to-end text intelligence system built on YouTube audience commentary for CRED, designed to transform unstructured public discourse into executive-ready strategic signals. 
Strategic Context: Why CRED Looks “Unprofitable” but Rational: 
This analysis is grounded in a behaviour-design lens, inspired by the business strategy discussed in the referenced video summary.

Core Insight from the Video

CRED’s business mirrors a 4-phase behaviour-engineering model used by companies like Jio, Ola, and PharmEasy:
Aggressive user acquisition via subsidies
Habituation – making the new behaviour effortless and default
Irreversibility – users become dependent on the system
Monetisation once switching costs are high
Despite high cash burn and reported losses (₹360 Cr loss; ₹727 spent per ₹1 earned), investors continue funding CRED because:
The user base represents the top ~1% of India by creditworthiness
Behavioural lock-in creates long-term defensibility
Monetisation opportunities (banking, tax, wealth, commerce) emerge after habit formation
This dashboard evaluates whether public sentiment signals align with this long-term behavioural thesis.

Key Capabilities Demonstrated:

1. End-to-End NLP & Text Intelligence Pipeline
Implemented via modular Python scripts:
Raw YouTube comment ingestion
Advanced text cleaning & filtering
(see Advanced Preprocessing (Cleaning & Filtering).py) 
Transformer-based sentiment analysis (BERT)
(see BERT.py) 
Topic discovery using BERTopic with UMAP + HDBSCAN
(see Topic_Modeling_Discove_Themes.py) 
Optional lexicon-based cross-validation using VADER
(see VADER (fast, great for social media).py) 
Keyword extraction per topic for interpretability
Unified dataset creation for Power BI
(see Create a unified, insight-rich dataset for Power BI.py) 
This pipeline converts raw discourse → structured analytical signals.

2. Advanced Sentiment Engineering (Beyond Positive/Negative)
Instead of shallow classification, the project derives:
Sentiment scores (1–5 scale, BERT-based)
Sentiment momentum
Sentiment volatility
Net sentiment skew
Coverage % and signal concentration
Topic-level aggregation and weighting
These metrics are engineered via DAX and support executive interpretation, not just reporting.

3. Executive-Grade Metrics (Power BI / DAX)
Examples include:
Net Sentiment Skew
Risk Signal Intensity
Growth Signal Concentration %
Topic Engagement Volume
Sentiment Volatility by Topic
Net Narrative Impact Decomposition (Waterfall)
These measures support risk–growth trade-off analysis, aligned with how VCs and strategy teams think.

🔹 Page 1 — Executive Overview (Board / VC Lens)<img width="1278" height="719" alt="Screenshot 2026-01-06 200020" src="https://github.com/user-attachments/assets/b77420e0-6071-4b19-a061-be51e109ede8" />

Purpose:
“What is the overall narrative state of the brand?”

Key Elements:

KPI cards (coverage, skew, risk intensity, growth concentration)
Audience sentiment distribution (BERT 1–5 star scale)
Executive sentiment signal split (Growth / Risk / Neutral)
Topic-level risk and growth signals
Auto-interpretable strategic summary

This page is optimized for fast scanning, investor updates, and leadership conversations.

🔹 Page 2 — Deep Diagnostic Intelligence (BRAVO Lens)<img width="1290" height="730" alt="Screenshot 2026-01-06 204203" src="https://github.com/user-attachments/assets/e0d4214e-4d1f-486f-9646-a2ee15a7dde4" />


Purpose:
“Why is the narrative behaving this way, and where should attention go?”

Key Visuals:

Topic Risk–Growth Strategic Map (scatter-based decision plane)
Sentiment volatility across discussion themes
Positive vs negative comment drivers by topic
Net Narrative Impact Decomposition (Waterfall)
% of total conversation driven by negative topics

This page demonstrates true text-analysis depth, not just visualization skill.

🧭 The BRAVO Framework (Applied)

The entire dashboard is structured around:

B – Behaviour: Engagement volume and habituation signals
R – Risk: Negative sentiment intensity and volatility
A – Anomaly: Topics with abnormal risk/growth divergence
V – Volatility: Narrative stability vs swings
O – Opportunity: Growth-led, low-risk discussion clusters

This converts unstructured text into actionable strategic intelligence.

🛠 Tech Stack
Python
pandas
transformers
BERTopic
umap
hdbscan
nltk
tqdm
Models
nlptown/bert-base-multilingual-uncased-sentiment
Analytics & BI
Power BI
Advanced DAX
Conditional formatting
Narrative tooltips
Design
Dark executive theme
Signal-first visual hierarchy
Decision-oriented layouts

📂 Repository Structure

├── data/
│   ├── youtube_comments_clean.csv
│   ├── youtube_comments_with_topics.csv
│   ├── youtube_comments_bert.csv
│   └── KPMG_Final_Insight_Dataset.csv
│
├── nlp_pipeline/
│   ├── Advanced Preprocessing (Cleaning & Filtering).py
│   ├── BERT.py
│   ├── VADER (fast, great for social media).py
│   ├── Topic_Modeling_Discove_Themes.py
│   └── Create a unified, insight-rich dataset for Power BI.py
│
├── powerbi/
│   ├── CRED_Brand_Intelligence.pbix
│
├── visuals/
│   └── dashboard_screenshots/
│
└── README.md


💡 Key Insights (Illustrative)

Audience sentiment around CRED is highly polarized, not neutral.
Nearly half of engagement signals growth potential, consistent with a behaviour-design strategy.
Risk signals are topic-specific, not systemic — indicating controllable narrative risks.
Certain topics exhibit high volatility, suggesting areas for communication intervention.
Growth-led topics exist that are low-risk but under-leveraged.
These insights align with how VCs evaluate long-term platform defensibility.

🚀 Why This Project Matters

This project demonstrates the ability to:
Translate unstructured text → strategic decisions
Design analytics for executives, not analysts
Combine ML, BI, and behavioural economics
Build dashboards that explain why, not just what
Relevant for roles in:
Strategy & Consulting (McKinsey / BCG / Big 4)
Venture Capital & Growth Intelligence
Product & Platform Analytics
Strategic Research

🔮 Potential Extensions

Narrative shift detection over time
Early-warning system for risk spikes
Competitive brand benchmarking
Real-time streaming comment ingestion


👤 Author

Akul Verma
MBA | Analytics & Strategy
Focused on decision intelligence, behaviour design, and executive analytics
“Data is not valuable until it changes a decision.”
