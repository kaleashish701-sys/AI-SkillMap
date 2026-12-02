import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3, json, os
from datetime import datetime

APP_TITLE = "SkillMap AI"
DB_PATH = "data/skillmap.db"

CAREERS = {
    "Data Scientist": {
        "weights": {"Python": 0.22, "Statistics": 0.20, "Mathematics": 0.16, "SQL": 0.14, "Data Analysis": 0.14, "Machine Learning": 0.14},
        "description": "Turn data into evidence-based decisions using statistics, programming and machine learning.",
        "projects": ["Student Performance Explorer", "Customer Churn Prediction", "Exploratory Data Analysis Dashboard"]
    },
    "Python Developer": {
        "weights": {"Python": 0.32, "Problem Solving": 0.20, "SQL": 0.14, "Git": 0.12, "APIs": 0.12, "Testing": 0.10},
        "description": "Build reliable applications, automate tasks and develop backend services with Python.",
        "projects": ["Personal Expense API", "File Organizer Automation", "Task Manager with SQLite"]
    },
    "Data Analyst": {
        "weights": {"Excel": 0.18, "SQL": 0.20, "Python": 0.16, "Statistics": 0.16, "Data Visualization": 0.18, "Communication": 0.12},
        "description": "Clean, explore and communicate data insights that help organizations make better decisions.",
        "projects": ["Retail Sales Dashboard", "Survey Insights Report", "Public Dataset Storytelling"]
    },
    "Web Developer": {
        "weights": {"HTML/CSS": 0.22, "JavaScript": 0.22, "Python": 0.16, "APIs": 0.14, "Git": 0.12, "Problem Solving": 0.14},
        "description": "Create responsive, accessible websites and connect them to useful backend services.",
        "projects": ["Responsive Portfolio Website", "Campus Event Portal", "Book Finder Web App"]
    },
    "AI/ML Engineer": {
        "weights": {"Python": 0.22, "Mathematics": 0.18, "Statistics": 0.16, "Machine Learning": 0.20, "Data Handling": 0.12, "Git": 0.12},
        "description": "Develop and evaluate machine-learning systems that learn patterns from data.",
        "projects": ["House Price Estimator", "Image Classifier on a Public Dataset", "Model Evaluation Comparison"]
    }
}

SKILL_OPTIONS = sorted(set(k for c in CAREERS.values() for k in c["weights"]))
LEVELS = ["Not started", "Beginner", "Basic", "Intermediate", "Advanced"]
LEVEL_SCORE = {"Not started": 0, "Beginner": 25, "Basic": 45, "Intermediate": 70, "Advanced": 90}

def readiness_score(career, skills):
    weights = CAREERS[career]["weights"]
    return round(sum(LEVEL_SCORE.get(skills.get(k, "Not started"), 0) * w for k, w in weights.items()))

def skill_analysis(career, skills):
    weights = CAREERS[career]["weights"]
    rows = []
    for skill, weight in weights.items():
        level = skills.get(skill, "Not started")
        score = LEVEL_SCORE.get(level, 0)
        rows.append({"Skill": skill, "Current level": level, "Score": score, "Importance": round(weight*100), "Gap": max(0, 70-score)})
    return pd.DataFrame(rows).sort_values(["Gap", "Importance"], ascending=[False, False])

def build_roadmap(career, skills):
    analysis = skill_analysis(career, skills)
    steps = []
    for _, row in analysis.iterrows():
        if row["Gap"] > 0:
            skill = row["Skill"]
            target = "Intermediate" if row["Score"] < 70 else "Advanced"
            steps.append({
                "skill": skill,
                "goal": f"Build {skill} from {row['Current level'].lower()} toward {target.lower()}",
                "action": f"Study the fundamentals of {skill}, practise with 3 small exercises, then complete one mini-project.",
                "duration": "1–2 weeks" if row["Score"] < 45 else "1 week"
            })
    return steps[:5]

def init_db():
    os.makedirs("data", exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, education TEXT, career TEXT,
            skills TEXT, score INTEGER, created_at TEXT)""")
        conn.commit()

def save_profile(name, education, career, skills, score):
    init_db()
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("INSERT INTO profiles(name, education, career, skills, score, created_at) VALUES(?,?,?,?,?,?)",
                     (name, education, career, json.dumps(skills), score, datetime.now().isoformat(timespec="seconds")))
        conn.commit()

def load_profiles():
    init_db()
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query("SELECT name, education, career, score, created_at FROM profiles ORDER BY id DESC LIMIT 20", conn)

st.set_page_config(page_title="SkillMap AI | Career Intelligence", page_icon="🧭", layout="wide", initial_sidebar_state="expanded")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:linear-gradient(135deg,#07111f 0%,#0b1728 55%,#101d32 100%); color:#eef4ff;}
section[data-testid="stSidebar"] {background:#0b1524;border-right:1px solid #20334c;}
.hero {padding:28px 30px;border:1px solid #29415e;border-radius:22px;background:linear-gradient(120deg,rgba(28,63,98,.75),rgba(17,34,57,.9));margin-bottom:22px;}
.eyebrow {color:#75e0c1;font-size:12px;font-weight:700;letter-spacing:2px;text-transform:uppercase;}
.hero h1 {font-family:'Space Grotesk',sans-serif;font-size:42px;line-height:1.05;margin:8px 0;color:#fff;}
.hero p {color:#b9c9dc;font-size:16px;margin:0;max-width:780px;}
.card {padding:18px 20px;border:1px solid #253d59;border-radius:16px;background:rgba(16,31,51,.88);height:100%;}
.card h3 {font-size:14px;color:#9fb4cc;margin:0 0 8px;font-weight:600;}
.metric {font-family:'Space Grotesk',sans-serif;font-size:32px;font-weight:700;color:#fff;}
.small {font-size:12px;color:#9fb4cc;}
.pill {display:inline-block;padding:5px 10px;border-radius:20px;background:#173d46;color:#8df0d0;font-size:12px;font-weight:700;}
.section-title {font-family:'Space Grotesk',sans-serif;color:#f3f7ff;font-size:22px;font-weight:700;margin:14px 0 8px;}
div[data-testid="stMetric"] {background:#10213a;padding:14px;border:1px solid #29415e;border-radius:14px;}
.stButton>button {background:linear-gradient(90deg,#28b99a,#4d8fe8);color:#061522;border:0;border-radius:10px;font-weight:800;padding:10px 20px;}
.stButton>button:hover {background:linear-gradient(90deg,#56d9ba,#72adff);color:#061522;border:0;}
div[data-baseweb="input"] input, div[data-baseweb="select"] {background:#12243b;}
label {color:#dce8f7!important;}
hr {border-color:#29415e;}
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🧭 SkillMap AI")
    st.caption("CAREER INTELLIGENCE • STUDENT EDITION")
    page = st.radio("NAVIGATION", ["Career Analyzer", "Learning Roadmap", "Project Ideas", "Saved Profiles", "About Project"])
    st.markdown("---")
    st.markdown("**Prototype status**")
    st.success("Offline-ready core analysis")
    st.caption("Recommendations are generated using a transparent, rule-based Python model.")

if page == "Career Analyzer":
    st.markdown("""<div class="hero"><div class="eyebrow">Your next step starts here</div>
    <h1>Build a career with<br>clarity, not guesswork.</h1>
    <p>Map your current skills against a career goal. Get a readiness estimate, discover skill gaps and turn them into a practical learning plan.</p></div>""", unsafe_allow_html=True)
    left, right = st.columns([1,1.35], gap="large")
    with left:
        st.markdown('<div class="section-title">01 / Your profile</div>', unsafe_allow_html=True)
        name = st.text_input("Your name", placeholder="Enter your name")
        education = st.selectbox("Education", ["BSc Computer Science", "BCA", "BTech / BE", "Diploma", "Other"])
        career = st.selectbox("Target career", list(CAREERS.keys()))
        st.info(CAREERS[career]["description"])
        st.markdown('<div class="section-title">02 / Rate your skills</div>', unsafe_allow_html=True)
        st.caption("Choose the level that best describes your current ability. Be honest—this improves the plan.")
        skill_values = {}
        for skill in CAREERS[career]["weights"]:
            skill_values[skill] = st.select_slider(skill, options=LEVELS, value="Not started", key=f"skill_{career}_{skill}")
        analyze = st.button("✨ Analyze my career readiness", use_container_width=True)
    with right:
        st.markdown('<div class="section-title">Your career intelligence</div>', unsafe_allow_html=True)
        if analyze:
            score = readiness_score(career, skill_values)
            analysis = skill_analysis(career, skill_values)
            gap_count = int((analysis["Gap"] > 0).sum())
            label = "Strong foundation" if score >= 70 else "Building momentum" if score >= 40 else "Your journey begins"
            a,b,c = st.columns(3)
            a.metric("Readiness estimate", f"{score}%")
            b.metric("Skills to improve", gap_count)
            c.metric("Target role", career)
            st.progress(score/100, text=f"{label} • based on your self-assessment")
            st.markdown("#### Skill gap analysis")
            fig = px.bar(analysis.sort_values("Score"), x="Score", y="Skill", orientation="h", color="Score",
                         range_x=[0,100], color_continuous_scale=["#e68b74","#eacb75","#40c9a5"])
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#dce8f7",
                              margin=dict(l=0,r=10,t=10,b=10), height=330, coloraxis_showscale=False,
                              xaxis=dict(gridcolor="#263c56", title="Skill level score"), yaxis_title="")
            st.plotly_chart(fig, use_container_width=True)
            st.markdown("#### Your strongest starting point")
            strongest = analysis.sort_values("Score", ascending=False).iloc[0]
            st.success(f"{strongest['Skill']} is currently your strongest rated skill ({strongest['Current level']}). Build on it while improving the highest-priority gaps.")
            roadmap = build_roadmap(career, skill_values)
            st.markdown("#### First actions")
            for i, item in enumerate(roadmap[:3], 1):
                st.markdown(f"**{i}. {item['goal']}**  \n{item['action']}")
            if st.button("💾 Save this assessment"):
                save_profile(name or "Student", education, career, skill_values, score)
                st.toast("Assessment saved on this computer.")
            result = {"student": name or "Student", "education": education, "career": career, "readiness_score": score,
                      "skills": skill_values, "skill_analysis": analysis.to_dict(orient="records"), "roadmap": roadmap}
            st.download_button("⬇ Download my career report (JSON)", json.dumps(result, indent=2), "skillmap_career_report.json", "application/json")
        else:
            st.markdown('<div class="card"><span class="pill">READY WHEN YOU ARE</span><h2 style="color:white;margin-top:18px;">A clearer path to your goal.</h2><p style="color:#a9bdd2;">Complete your profile and skill ratings, then run the analysis to see your readiness estimate, skill gaps and recommended next actions.</p><br><div class="small">WHAT YOU WILL GET</div><ul style="color:#dce8f7;line-height:2;"><li>Weighted career readiness score</li><li>Visual skill gap analysis</li><li>Prioritized learning actions</li><li>Downloadable personal report</li></ul></div>', unsafe_allow_html=True)

elif page == "Learning Roadmap":
    st.markdown('<div class="hero"><div class="eyebrow">From ambition to action</div><h1>Your learning roadmap.</h1><p>Use this sample roadmap as a starting sequence. Adjust the pace to your available study time.</p></div>', unsafe_allow_html=True)
    career = st.selectbox("Choose a career path", list(CAREERS.keys()))
    sample = {"Data Scientist":["Python foundations","Statistics and probability","SQL and data handling","Exploratory data analysis","Machine learning fundamentals","Model evaluation and portfolio"],
              "Python Developer":["Python fundamentals","Functions, modules and OOP","Git and debugging","SQL and databases","APIs and backend basics","Testing and deployment"],
              "Data Analyst":["Spreadsheets and data cleaning","SQL queries","Statistics fundamentals","Python with Pandas","Data visualization","Insight storytelling and portfolio"],
              "Web Developer":["HTML and semantic structure","CSS and responsive layouts","JavaScript fundamentals","Git and GitHub","Backend APIs with Python","Deployment and accessibility"],
              "AI/ML Engineer":["Python programming","Linear algebra and statistics","Data preparation","Supervised learning","Model evaluation","Deployment and responsible AI"]}
    for i, item in enumerate(sample[career],1):
        with st.expander(f"Phase {i:02d}  •  {item}", expanded=(i==1)):
            st.write("**Outcome:** Understand the core concepts and demonstrate them through small practical exercises.")
            st.write("**Practice:** Complete 3 exercises and document one learning takeaway.")
    st.caption("The sequence is an educational guide, not a guaranteed job-placement plan.")

elif page == "Project Ideas":
    st.markdown('<div class="hero"><div class="eyebrow">Build proof of skill</div><h1>Projects that make learning visible.</h1><p>Choose a project aligned with your target role. Start small, document your process and publish your work.</p></div>', unsafe_allow_html=True)
    career = st.selectbox("Select your career goal", list(CAREERS.keys()), key="projectcareer")
    for i, idea in enumerate(CAREERS[career]["projects"],1):
        st.markdown(f'<div class="card" style="margin-bottom:12px;"><span class="pill">PROJECT {i:02d}</span><h3 style="color:white;font-size:18px;margin-top:10px;">{idea}</h3><p class="small">Suggested portfolio project • Define a clear problem, use a public or sample dataset, explain your approach and show the result.</p></div>', unsafe_allow_html=True)

elif page == "Saved Profiles":
    st.markdown('<div class="hero"><div class="eyebrow">Your progress archive</div><h1>Saved assessments.</h1><p>Assessments saved from this application are stored locally in a SQLite database on this computer.</p></div>', unsafe_allow_html=True)
    try:
        df = load_profiles()
        if len(df):
            st.dataframe(df, use_container_width=True, hide_index=True)
            st.download_button("Download saved profiles (CSV)", df.to_csv(index=False), "skillmap_saved_profiles.csv", "text/csv")
        else:
            st.info("No saved assessments yet. Run an analysis and select Save this assessment.")
    except Exception as e:
        st.error(f"Could not load saved profiles: {e}")

else:
    st.markdown('<div class="hero"><div class="eyebrow">Project information</div><h1>About SkillMap AI.</h1><p>A Python-based career-readiness and skill-gap analysis prototype designed to help students plan their learning journey.</p></div>', unsafe_allow_html=True)
    st.subheader("How the system works")
    st.write("1. The user selects a target career and rates relevant skills. 2. Python maps skill levels to numeric scores. 3. A weighted formula estimates readiness. 4. The system compares each skill with a target benchmark and prioritizes learning actions. 5. The user can save and export the assessment.")
    st.subheader("Core calculation")
    st.code("Readiness Score = Σ (Skill Score × Career Weight)", language="text")
    st.write("Skill levels are mapped to scores: Not started = 0, Beginner = 25, Basic = 45, Intermediate = 70, Advanced = 90. Career weights sum to 1.0.")
    st.warning("This is a decision-support prototype, not a psychometric test, recruitment tool or guarantee of employment. Results depend on honest self-assessment and the predefined skill-weight model.")
    st.subheader("Technology")
    st.write("Python • Streamlit • Pandas • Plotly • SQLite • JSON")
