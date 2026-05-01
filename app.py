import streamlit as st
import re
import nltk
import pdfplumber
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)

lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

# ── Skills Database ────────────────────────────────────
job_skills = {
    # Tech & Engineering
    "Data Science":          ["python", "machine learning", "sql", "tensorflow", "pandas", "numpy", "statistics", "keras", "scikit-learn", "deep learning"],
    "Data Analyst":          ["excel", "sql", "python", "tableau", "power bi", "statistics", "pandas", "data visualization", "reporting"],
    "Machine Learning Engineer": ["python", "tensorflow", "pytorch", "scikit-learn", "mlops", "docker", "api", "deep learning", "model deployment"],
    "AI Engineer":           ["python", "nlp", "computer vision", "transformers", "huggingface", "pytorch", "tensorflow", "openai", "llm"],
    "Java Developer":        ["java", "spring", "hibernate", "maven", "sql", "oop", "microservices", "junit", "rest api"],
    "Python Developer":      ["python", "django", "flask", "fastapi", "sql", "rest api", "celery", "redis", "docker"],
    "Web Developer":         ["html", "css", "javascript", "react", "nodejs", "typescript", "bootstrap", "tailwind", "mongodb"],
    "Frontend Developer":    ["html", "css", "javascript", "react", "vue", "typescript", "figma", "responsive design", "redux"],
    "Backend Developer":     ["nodejs", "python", "java", "sql", "rest api", "docker", "microservices", "redis", "postgresql"],
    "Full Stack Developer":  ["html", "css", "javascript", "react", "nodejs", "sql", "mongodb", "docker", "git"],
    "DevOps Engineer":       ["docker", "kubernetes", "jenkins", "aws", "linux", "git", "terraform", "ansible", "ci/cd"],
    "Cloud Engineer":        ["aws", "azure", "gcp", "docker", "kubernetes", "terraform", "networking", "linux", "iam"],
    "Cybersecurity Analyst": ["network security", "penetration testing", "firewall", "siem", "linux", "python", "ethical hacking", "vulnerability assessment"],
    "Android Developer":     ["java", "kotlin", "android", "firebase", "xml", "flutter", "sdk", "retrofit", "mvvm"],
    "iOS Developer":         ["swift", "xcode", "objective-c", "ios", "cocoapods", "rest api", "mvvm", "core data"],
    "Flutter Developer":     ["flutter", "dart", "firebase", "rest api", "state management", "android", "ios", "bloc"],
    "Database Administrator":["sql", "mysql", "oracle", "mongodb", "postgresql", "redis", "nosql", "backup", "performance tuning"],
    "Blockchain Developer":  ["solidity", "ethereum", "web3", "smart contracts", "blockchain", "javascript", "python", "nft"],
    "Game Developer":        ["unity", "unreal engine", "c++", "c#", "opengl", "game design", "physics engine", "3d modeling"],
    "Embedded Systems":      ["c", "c++", "microcontroller", "rtos", "uart", "spi", "i2c", "arm", "pcb design"],
    "Network Engineer":      ["cisco", "routing", "switching", "tcp/ip", "firewall", "vpn", "linux", "network monitoring"],
    "QA Engineer":           ["selenium", "manual testing", "automation", "jira", "python", "api testing", "test cases", "agile"],
    "UI/UX Designer":        ["figma", "adobe xd", "sketch", "prototyping", "wireframing", "user research", "css", "design system"],

    # Business & Management
    "Product Manager":       ["product roadmap", "agile", "scrum", "jira", "user stories", "stakeholder management", "data analysis", "wireframing"],
    "Business Analyst":      ["business requirements", "sql", "excel", "power bi", "process mapping", "stakeholder management", "agile", "documentation"],
    "Project Manager":       ["project planning", "agile", "scrum", "risk management", "jira", "ms project", "budget management", "stakeholder management"],
    "Scrum Master":          ["scrum", "agile", "jira", "sprint planning", "retrospective", "kanban", "team facilitation", "confluence"],

    # Finance & Accounting
    "Financial Analyst":     ["excel", "financial modelling", "sql", "power bi", "valuation", "accounting", "forecasting", "bloomberg"],
    "Accountant":            ["tally", "excel", "gst", "accounting", "financial reporting", "tds", "balance sheet", "audit"],
    "Investment Analyst":    ["financial modelling", "excel", "bloomberg", "valuation", "equity research", "python", "portfolio management"],

    # Marketing & Sales
    "Digital Marketer":      ["seo", "google ads", "facebook ads", "content marketing", "email marketing", "analytics", "social media", "copywriting"],
    "SEO Specialist":        ["seo", "google analytics", "keyword research", "backlinks", "on-page seo", "technical seo", "ahrefs", "semrush"],
    "Content Writer":        ["content writing", "copywriting", "seo", "blog", "social media", "editing", "research", "wordpress"],
    "Sales Manager":         ["crm", "salesforce", "negotiation", "lead generation", "b2b", "cold calling", "pipeline management", "excel"],

    # Healthcare & Science
    "Clinical Data Analyst": ["sas", "r", "python", "clinical trials", "sql", "statistics", "fda", "data management"],
    "Bioinformatics":        ["python", "r", "bioinformatics", "genomics", "sql", "statistics", "linux", "machine learning"],
    "Pharmacist":            ["pharmacology", "drug dispensing", "patient counselling", "clinical pharmacy", "inventory management"],

    # Design & Creative
    "Graphic Designer":      ["photoshop", "illustrator", "figma", "indesign", "typography", "branding", "logo design", "color theory"],
    "Video Editor":          ["premiere pro", "after effects", "davinci resolve", "color grading", "motion graphics", "storytelling"],
    "3D Designer":           ["blender", "3ds max", "maya", "autocad", "3d modeling", "rendering", "texturing", "animation"],

    # Engineering (Non-IT)
    "Mechanical Engineer":   ["autocad", "solidworks", "catia", "ansys", "thermodynamics", "manufacturing", "fea", "cfd"],
    "Civil Engineer":        ["autocad", "staad pro", "revit", "structural design", "surveying", "ms project", "construction management"],
    "Electrical Engineer":   ["matlab", "plc", "autocad", "circuit design", "power systems", "scada", "embedded systems"],
    "Automobile Engineer":   ["autocad", "catia", "solidworks", "vehicle dynamics", "engine design", "manufacturing", "ansys", "matlab"],

    # HR & Admin
    "HR Manager":            ["recruitment", "payroll", "performance management", "employee relations", "hris", "excel", "labour law", "onboarding"],
    "HR Recruiter":          ["sourcing", "linkedin", "ats", "interviewing", "job posting", "negotiation", "excel", "communication"],

    # Education
    "Data Science Trainer":  ["python", "machine learning", "teaching", "curriculum design", "sql", "statistics", "communication", "mentoring"],
    "Software Trainer":      ["java", "python", "teaching", "curriculum design", "communication", "lms", "mentoring"],
}

# ── Functions ──────────────────────────────────────────
def clean_text(text):
    text = text.lower()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'\S+@\S+', '', text)
    text = re.sub(r'[^a-z\s/]', '', text)
    words = text.split()
    words = [lemmatizer.lemmatize(w) for w in words if w not in stop_words]
    return ' '.join(words)

def extract_text_from_pdf(uploaded_file):
    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def skill_gap(resume_text, job_role):
    resume_lower = resume_text.lower()
    required = job_skills[job_role]
    matched = [s for s in required if s in resume_lower]
    missing = [s for s in required if s not in resume_lower]
    score = round(len(matched) / len(required) * 100, 2)
    return matched, missing, score

def other_matching_roles(resume_text, selected_role):
    results = []
    for role, skills in job_skills.items():
        if role == selected_role:
            continue
        resume_lower = resume_text.lower()
        matched = [s for s in skills if s in resume_lower]
        score = round(len(matched) / len(skills) * 100, 2)
        if score > 0:
            results.append((role, score, matched))
    results.sort(key=lambda x: x[1], reverse=True)
    return results[:5]

# ── UI ─────────────────────────────────────────────────
st.set_page_config(page_title="ResumeAI", layout="wide", page_icon="⚡")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&family=Inter:wght@400;600;800&display=swap');

*, body, .main { font-family: 'Inter', sans-serif; background-color: #080c14; color: #e2e8f0; }
.block-container { padding: 1.5rem 2rem; max-width: 1400px; }

/* Header */
.header-box {
    background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
    border: 1px solid #3b82f6;
    border-radius: 16px;
    padding: 24px 32px;
    margin-bottom: 24px;
    display: flex;
    align-items: center;
    gap: 16px;
}
.header-title { font-size: 2rem; font-weight: 800; color: #fff; letter-spacing: -1px; }
.header-sub { font-family: 'JetBrains Mono', monospace; color: #64748b; font-size: 0.85rem; margin-top: 4px; }
.badge {
    background: #1d4ed8;
    color: #bfdbfe;
    font-size: 0.7rem;
    font-family: 'JetBrains Mono', monospace;
    padding: 3px 10px;
    border-radius: 999px;
    display: inline-block;
    margin: 2px;
}

/* Upload zone */
.upload-zone {
    background: #0f172a;
    border: 2px dashed #334155;
    border-radius: 14px;
    padding: 24px;
    text-align: center;
    transition: all 0.3s;
}

/* Cards */
.metric-card {
    background: #0f172a;
    border: 1px solid #1e3a5f;
    border-radius: 14px;
    padding: 20px 24px;
    margin-bottom: 16px;
}
.score-number {
    font-size: 4rem;
    font-weight: 900;
    font-family: 'JetBrains Mono', monospace;
    line-height: 1;
}

/* Skill pills */
.skill-have {
    display: inline-block;
    background: #052e16;
    border: 1px solid #16a34a;
    color: #4ade80;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.8rem;
    padding: 6px 14px;
    border-radius: 8px;
    margin: 4px;
}
.skill-need {
    display: inline-block;
    background: #1c0a0a;
    border: 1px solid #dc2626;
    color: #f87171;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.8rem;
    padding: 6px 14px;
    border-radius: 8px;
    margin: 4px;
}

/* Role cards */
.role-card {
    background: #0f172a;
    border: 1px solid #1e3a5f;
    border-left: 4px solid #3b82f6;
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 10px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.role-name { font-weight: 700; font-size: 1rem; color: #e2e8f0; }
.role-score { font-family: 'JetBrains Mono', monospace; font-size: 1.4rem; font-weight: 900; }
.role-skills { color: #64748b; font-size: 0.8rem; margin-top: 4px; }

/* Section label */
.section-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    color: #3b82f6;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

/* Divider */
.tech-divider {
    border: none;
    border-top: 1px solid #1e293b;
    margin: 24px 0;
}

/* Button override */
div.stButton > button {
    background: linear-gradient(135deg, #1d4ed8, #7c3aed);
    color: white;
    font-weight: 700;
    font-family: 'JetBrains Mono', monospace;
    border: none;
    border-radius: 10px;
    padding: 12px 24px;
    font-size: 1rem;
    width: 100%;
    letter-spacing: 1px;
    transition: all 0.2s;
}
div.stButton > button:hover { opacity: 0.85; transform: translateY(-1px); }

/* Progress bar */
.stProgress > div > div { background: linear-gradient(90deg, #1d4ed8, #7c3aed); border-radius: 999px; }

/* Selectbox */
.stSelectbox > div { background: #0f172a; border: 1px solid #334155; border-radius: 10px; }

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #080c14; }
::-webkit-scrollbar-thumb { background: #334155; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ── Header ──────────────────────────────────────────────
st.markdown("""
<div class="header-box">
    <div>
        <div class="header-title">⚡ ResumeAI <span style="color:#3b82f6">Scanner</span></div>
        <div class="header-sub">// NLP · TF-IDF · Cosine Similarity · Skill Intelligence</div>
        <div style="margin-top:8px">
            <span class="badge">v2.0</span>
            <span class="badge">50+ Job Roles</span>
            <span class="badge">Skill Gap Analysis</span>
            <span class="badge">AI Powered</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Input ───────────────────────────────────────────────
col1, col2 = st.columns([1.2, 0.8])

with col1:
    st.markdown('<div class="section-label">// Upload Resume</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Drop your PDF resume here", type=["pdf"], label_visibility="collapsed")
    resume_text = ""
    if uploaded_file:
        resume_text = extract_text_from_pdf(uploaded_file)
        st.markdown(f"""
        <div style="background:#052e16;border:1px solid #16a34a;border-radius:10px;padding:12px 16px;margin-top:8px">
            <span style="color:#4ade80;font-family:'JetBrains Mono',monospace;font-size:0.85rem">
            ✔ {uploaded_file.name} &nbsp;|&nbsp; {len(resume_text)} chars extracted
            </span>
        </div>
        """, unsafe_allow_html=True)
        with st.expander("👁 Preview extracted text"):
            st.code(resume_text[:800] + "...", language=None)

with col2:
    st.markdown('<div class="section-label">// Target Role</div>', unsafe_allow_html=True)

    categories = {
        "🤖 AI & Data":        ["Data Science", "Data Analyst", "Machine Learning Engineer", "AI Engineer", "Clinical Data Analyst", "Bioinformatics", "Data Science Trainer"],
        "💻 Software Dev":     ["Python Developer", "Java Developer", "Full Stack Developer", "Backend Developer", "Frontend Developer", "Web Developer", "QA Engineer", "Blockchain Developer", "Game Developer"],
        "📱 Mobile & Design":  ["Android Developer", "iOS Developer", "Flutter Developer", "UI/UX Designer", "Graphic Designer", "Video Editor", "3D Designer"],
        "☁️ Infra & Cloud":    ["DevOps Engineer", "Cloud Engineer", "Cybersecurity Analyst", "Network Engineer", "Database Administrator", "Embedded Systems"],
        "📊 Business":         ["Product Manager", "Business Analyst", "Project Manager", "Scrum Master"],
        "💰 Finance":          ["Financial Analyst", "Accountant", "Investment Analyst"],
        "📣 Marketing":        ["Digital Marketer", "SEO Specialist", "Content Writer", "Sales Manager"],
        "🏥 Healthcare":       ["Pharmacist"],
        "⚙️ Engineering":      ["Mechanical Engineer", "Civil Engineer", "Electrical Engineer", "Automobile Engineer"],
        "👥 HR & Education":   ["HR Manager", "HR Recruiter", "Software Trainer"],
    }

    category = st.selectbox("Field", list(categories.keys()))
    job_role  = st.selectbox("Job Role", categories[category])
    st.markdown("<br>", unsafe_allow_html=True)
    analyse   = st.button("⚡ SCAN RESUME")

# ── Results ─────────────────────────────────────────────
if analyse:
    if not resume_text:
        st.error("⚠ No resume uploaded. Please upload a PDF first.")
    else:
        matched, missing, score = skill_gap(resume_text, job_role)

        st.markdown('<hr class="tech-divider">', unsafe_allow_html=True)

        # Score row
        c1, c2, c3 = st.columns([1, 1, 1])

        color = "#4ade80" if score >= 70 else "#facc15" if score >= 40 else "#f87171"
        status = "STRONG MATCH" if score >= 70 else "MODERATE MATCH" if score >= 40 else "LOW MATCH"

        with c1:
            st.markdown(f"""
            <div class="metric-card" style="border-color:{color}40">
                <div class="section-label">// Skill Match Score</div>
                <div class="score-number" style="color:{color}">{score}%</div>
                <div style="color:{color};font-size:0.8rem;font-family:'JetBrains Mono',monospace;margin-top:8px">{status}</div>
            </div>
            """, unsafe_allow_html=True)

        with c2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="section-label">// Skills Matched</div>
                <div class="score-number" style="color:#4ade80">{len(matched)}</div>
                <div style="color:#64748b;font-size:0.8rem;font-family:'JetBrains Mono',monospace;margin-top:8px">out of {len(job_skills[job_role])} required</div>
            </div>
            """, unsafe_allow_html=True)

        with c3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="section-label">// Skills to Add</div>
                <div class="score-number" style="color:#f87171">{len(missing)}</div>
                <div style="color:#64748b;font-size:0.8rem;font-family:'JetBrains Mono',monospace;margin-top:8px">missing from resume</div>
            </div>
            """, unsafe_allow_html=True)

        st.progress(score / 100)
        st.markdown('<hr class="tech-divider">', unsafe_allow_html=True)

        # Skills breakdown
        col_a, col_b = st.columns(2)

        with col_a:
            st.markdown('<div class="section-label">// Skills You Have ✔</div>', unsafe_allow_html=True)
            if matched:
                pills = "".join([f'<span class="skill-have">✔ {s}</span>' for s in matched])
                st.markdown(f'<div style="line-height:2.2">{pills}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<span style="color:#64748b">No matching skills found in resume.</span>', unsafe_allow_html=True)

        with col_b:
            st.markdown('<div class="section-label">// Add These to Your Resume ✘</div>', unsafe_allow_html=True)
            if missing:
                pills = "".join([f'<span class="skill-need">✘ {s}</span>' for s in missing])
                st.markdown(f'<div style="line-height:2.2">{pills}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<span style="color:#4ade80">You have all required skills!</span>', unsafe_allow_html=True)

        st.markdown('<hr class="tech-divider">', unsafe_allow_html=True)

        # Other roles
        st.markdown('<div class="section-label">// Other Roles You Can Apply For</div>', unsafe_allow_html=True)
        other_roles = other_matching_roles(resume_text, job_role)

        if other_roles:
            for role, sc, skills in other_roles:
                bar_color = "#4ade80" if sc >= 70 else "#facc15" if sc >= 40 else "#f87171"
                st.markdown(f"""
                <div class="role-card">
                    <div>
                        <div class="role-name">{role}</div>
                        <div class="role-skills">Matched: {", ".join(skills)}</div>
                    </div>
                    <div class="role-score" style="color:{bar_color}">{sc}%</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<span style="color:#64748b">No other matching roles found.</span>', unsafe_allow_html=True)

        st.markdown('<hr class="tech-divider">', unsafe_allow_html=True)
        st.markdown('<div style="color:#334155;font-family:JetBrains Mono,monospace;font-size:0.75rem;text-align:center">// ResumeAI · Built with Python · NLP · scikit-learn · Streamlit</div>', unsafe_allow_html=True)