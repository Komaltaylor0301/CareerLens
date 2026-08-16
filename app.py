import streamlit as st
import pandas as pd
import joblib
import numpy as np

st.set_page_config(
    page_title="CareerLens",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- Styling ----------
st.markdown("""
<style>
    .stApp {
        background:
            radial-gradient(circle at 10% 5%, rgba(99,102,241,.12), transparent 25%),
            radial-gradient(circle at 95% 10%, rgba(236,72,153,.10), transparent 25%),
            #f7f8fc;
    }

    .block-container {
        max-width: 1180px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .hero {
        padding: 28px 30px;
        border-radius: 24px;
        background: linear-gradient(135deg, #4f46e5, #7c3aed 55%, #ec4899);
        color: white;
        box-shadow: 0 18px 40px rgba(79,70,229,.22);
        margin-bottom: 25px;
    }

    .hero h1 {
        font-size: 42px;
        margin: 0;
        font-weight: 800;
        letter-spacing: -1px;
    }

    .hero p {
        font-size: 16px;
        margin: 8px 0 0;
        opacity: .92;
    }

    .mini-badge {
        display: inline-block;
        margin-top: 15px;
        padding: 6px 11px;
        border-radius: 999px;
        background: rgba(255,255,255,.18);
        font-size: 12px;
        font-weight: 700;
    }

    .section-card {
        background: white;
        border: 1px solid #e8eaf0;
        border-radius: 20px;
        padding: 22px;
        box-shadow: 0 8px 25px rgba(15,23,42,.06);
        margin-bottom: 20px;
    }

    .result-card {
        background: linear-gradient(135deg, #eef2ff, #faf5ff);
        border: 1px solid #dfe3ff;
        border-radius: 22px;
        padding: 25px;
        text-align: center;
        box-shadow: 0 12px 30px rgba(79,70,229,.08);
    }

    .career-icon {
        font-size: 44px;
    }

    .career-title {
        font-size: 30px;
        font-weight: 800;
        color: #312e81;
        margin: 4px 0;
    }

    .match {
        display: inline-block;
        padding: 7px 13px;
        border-radius: 999px;
        background: #e0e7ff;
        color: #3730a3;
        font-weight: 800;
        font-size: 13px;
    }

    .rec-card {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 16px;
        padding: 16px;
        margin-bottom: 12px;
    }

    .rec-name {
        font-size: 16px;
        font-weight: 750;
    }

    .small {
        color: #667085;
        font-size: 13px;
        line-height: 1.55;
    }

    div[data-testid="stMetric"] {
        background: white;
        border: 1px solid #e8eaf0;
        padding: 14px;
        border-radius: 16px;
        box-shadow: 0 5px 18px rgba(15,23,42,.05);
    }

    .footer {
        text-align: center;
        color: #98a2b3;
        font-size: 12px;
        padding-top: 15px;
    }
</style>
""", unsafe_allow_html=True)

# ---------- Model ----------
bundle = joblib.load("model.pkl")
model = bundle["model"]
features = bundle["features"]

career_info = {
    "Data Analyst": {
        "icon": "📊",
        "description": "Analyzes data, finds trends and creates insights that support business decisions.",
        "skills": "SQL • Excel • Statistics • Python • Power BI / Tableau"
    },
    "Data Scientist": {
        "icon": "🧠",
        "description": "Uses statistics, programming and machine learning to solve data-driven problems.",
        "skills": "Python • Statistics • Machine Learning • SQL • Data Visualization"
    },
    "Machine Learning Engineer": {
        "icon": "🤖",
        "description": "Builds, tests and deploys machine learning models and intelligent applications.",
        "skills": "Python • ML • Problem Solving • Model Deployment"
    },
    "Business Analyst": {
        "icon": "💼",
        "description": "Connects business needs with data to improve processes and support decisions.",
        "skills": "Communication • Excel • SQL • Statistics • Problem Solving"
    },
    "Web Developer": {
        "icon": "🌐",
        "description": "Designs and develops websites and web applications using modern technologies.",
        "skills": "HTML • CSS • JavaScript • Web Development • Problem Solving"
    },
    "Database Administrator": {
        "icon": "🗄️",
        "description": "Manages databases, security, performance, backups and data availability.",
        "skills": "SQL • Database • Problem Solving • Python"
    }
}

# ---------- Header ----------
st.markdown("""
<div class="hero">
    <h1>🎯 CareerLens</h1>
    <p>AI-Based Career Path Insight & Recommendation System</p>
    <span class="mini-badge">MACHINE LEARNING • SKILL ANALYTICS • CAREER INSIGHTS</span>
</div>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("## 🎯 CareerLens")
    st.markdown("### About the Project")
    st.write(
        "CareerLens uses a Random Forest machine-learning model "
        "to analyze skill ratings and suggest suitable career paths."
    )
    st.divider()
    st.markdown("### 📌 Rating Guide")
    st.write("1–3  → Beginner")
    st.write("4–6  → Intermediate")
    st.write("7–8  → Advanced")
    st.write("9–10 → Excellent")
    st.divider()
    st.caption("BCA Data Science Mini Project")

# ---------- Input ----------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.subheader("🚀 Discover Your Career Path")
st.write("Rate your current skill level from **1 (Beginner)** to **10 (Excellent)**.")

icons = {
    "Python":"🐍", "SQL":"🗃️", "Excel":"📗", "Statistics":"📐",
    "Communication":"💬", "Problem_Solving":"🧩",
    "Data_Visualization":"📊", "Machine_Learning":"🤖",
    "Web_Development":"🌐", "Database":"🗄️"
}

values = {}
col1, col2 = st.columns(2)

for i, feature in enumerate(features):
    target = col1 if i % 2 == 0 else col2
    with target:
        values[feature] = st.slider(
            f"{icons[feature]} {feature.replace('_', ' ')}",
            min_value=1,
            max_value=10,
            value=5
        )

st.markdown("</div>", unsafe_allow_html=True)

analyze = st.button("✨ Analyze My Career Path", use_container_width=True, type="primary")

# ---------- Prediction ----------
if analyze:
    input_df = pd.DataFrame([values], columns=features)
    probabilities = model.predict_proba(input_df)[0]

    ranked = sorted(
        zip(model.classes_, probabilities),
        key=lambda x: x[1],
        reverse=True
    )

    best_career = ranked[0][0]
    best_score = ranked[0][1] * 100
    info = career_info[best_career]

    st.markdown("## 🏆 Your Career Insight")

    left, right = st.columns([1.35, 1])

    with left:
        st.markdown(f"""
        <div class="result-card">
            <div class="career-icon">{info["icon"]}</div>
            <div class="career-title">{best_career}</div>
            <span class="match">AI Match Score: {best_score:.1f}%</span>
            <p class="small" style="margin-top:16px;">{info["description"]}</p>
            <p class="small"><b>Recommended Skills:</b><br>{info["skills"]}</p>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("### 📈 Your Skill Profile")
        chart_df = pd.DataFrame({
            "Skill": [x.replace("_", " ") for x in features],
            "Rating": list(values.values())
        }).set_index("Skill")
        st.bar_chart(chart_df, height=330)

    st.markdown("### 🥇 Top 3 Career Matches")

    top3 = ranked[:3]
    cols = st.columns(3)

    for i, (career, prob) in enumerate(top3):
        with cols[i]:
            icon = career_info[career]["icon"]
            st.markdown(f"""
            <div class="rec-card">
                <div class="rec-name">{icon} {career}</div>
                <div class="small">AI suitability score</div>
            </div>
            """, unsafe_allow_html=True)
            st.progress(float(prob))
            st.caption(f"{prob*100:.1f}% match")

    st.markdown("### 💡 CareerLens Insight")
    strongest = sorted(values.items(), key=lambda x: x[1], reverse=True)[:3]
    weakest = sorted(values.items(), key=lambda x: x[1])[:2]

    st.success(
        f"Your strongest skills are **{strongest[0][0].replace('_',' ')}, "
        f"{strongest[1][0].replace('_',' ')} and "
        f"{strongest[2][0].replace('_',' ')}**."
    )
    st.info(
        f"Consider improving **{weakest[0][0].replace('_',' ')}** and "
        f"**{weakest[1][0].replace('_',' ')}** to broaden your career options."
    )

    st.markdown("### 📊 Model Information")
    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric("Algorithm", "Random Forest")
    with m2:
        st.metric("Career Classes", len(model.classes_))
    with m3:
        st.metric("Model Status", "Ready")

st.markdown(
    '<div class="footer">CareerLens • BCA Data Science Mini Project • '
    'Educational decision-support application</div>',
    unsafe_allow_html=True
)
