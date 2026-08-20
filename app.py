import streamlit as st

st.set_page_config(
    page_title="ML Hub",
    page_icon="📌",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Prompt:wght@300;500;700&family=Orbitron:wght@700&display=swap');

/* Main App Layout */
.stApp {
    background: #ffffff;
    background-image:
        radial-gradient(circle at 20% 20%, rgba(56, 189, 248, 0.08) 0%, transparent 40%),
        radial-gradient(circle at 80% 70%, rgba(186, 230, 253, 0.15) 0%, transparent 40%),
        linear-gradient(rgba(14, 165, 233, 0.04) 1px, transparent 1px),
        linear-gradient(90deg, rgba(14, 165, 233, 0.04) 1px, transparent 1px);
    background-size: auto, auto, 40px 40px, 40px 40px;
}
html, body, [class*="css"] { font-family: 'Prompt', sans-serif; }

/* Hero Section */
.hero {
    text-align: center;
    padding: 30px 10px 10px 10px;
}
.hero h1 {
    font-family: 'Orbitron', sans-serif;
    font-size: 3rem;
    background: linear-gradient(90deg, #0284c7, #0ea5e9, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0;
}
.hero p { color: #475569; letter-spacing: 1px; margin-top: 6px; }

/* Cards */
.card {
    background: #f8fafc;
    border: 1px solid #bae6fd;
    border-radius: 18px;
    padding: 22px;
    height: 250px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    backdrop-filter: blur(8px);
    transition: all .3s ease;
    margin-bottom: 18px;
    box-shadow: 0 4px 15px rgba(14, 165, 233, 0.06);
}
.card:hover {
    transform: translateY(-6px);
    border-color: #38bdf8;
    box-shadow: 0 8px 25px rgba(14, 165, 233, 0.2);
}
.card .icon { font-size: 2.2rem; }
.card h3 { color: #0f172a; margin: 8px 0 4px 0; font-size: 1.15rem; font-weight: 700; }
.card p { color: #475569; font-size: 0.85rem; line-height: 1.4; }

/* Buttons */
.btn {
    display: block;
    text-align: center;
    text-decoration: none !important;
    padding: 10px;
    border-radius: 10px;
    font-weight: 600;
    color: #ffffff !important;
    background: linear-gradient(90deg, #0284c7, #0ea5e9);
    transition: all .2s;
    box-shadow: 0 4px 12px rgba(14, 165, 233, 0.25);
}
.btn:hover {
    filter: brightness(1.05);
    box-shadow: 0 6px 18px rgba(14, 165, 233, 0.35);
}

footer, #MainMenu { visibility: hidden; }
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"] { visibility: visible !important; }

/* Sidebar Styling */
[data-testid="stSidebar"] {
    background: #f8fafc;
    border-right: 1px solid #bae6fd;
}
[data-testid="stSidebarNav"] {
    padding-top: 6px;
}
[data-testid="stSidebarNav"]::before {
    content: "MACHINE LEARNING HUB";
    display: block;
    margin: 14px 16px 12px 16px;
    padding-bottom: 12px;
    border-bottom: 1px solid #bae6fd;
    font-family: 'Orbitron', sans-serif;
    font-size: 0.78rem;
    letter-spacing: 1.5px;
    background: linear-gradient(90deg, #0284c7, #0ea5e9, #38bdf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
[data-testid="stSidebarNav"] a {
    margin: 2px 10px;
    padding: 10px 14px !important;
    border-radius: 10px;
    color: #475569 !important;
    font-family: 'Prompt', sans-serif;
    font-weight: 500;
    transition: all .2s ease;
}
[data-testid="stSidebarNav"] a:hover {
    background: #e0f2fe;
    color: #0284c7 !important;
}
[data-testid="stSidebarNav"] a[aria-current="page"] {
    background: linear-gradient(90deg, #f0f9ff, #e0f2fe);
    color: #0284c7 !important;
    box-shadow: inset 3px 0 0 #0ea5e9;
}

/* เปลี่ยนข้อความเมนู: app -> หน้าหลัก, about -> ผู้พัฒนา */
[data-testid="stSidebarNav"] li:nth-child(1) a * { font-size: 0 !important; }
[data-testid="stSidebarNav"] li:nth-child(1) a::after { content: "หน้าหลัก"; font-size: 1rem !important; }
[data-testid="stSidebarNav"] li:nth-child(2) a * { font-size: 0 !important; }
[data-testid="stSidebarNav"] li:nth-child(2) a::after { content: "ผู้พัฒนา"; font-size: 1rem !important; }
</style>

<div class="hero">
    <h1>MACHINE LEARNING HUB</h1>
    <p>ศูนย์รวมเว็บแอปพลิเคชัน Machine Learning</p>
</div>
""", unsafe_allow_html=True)

st.write("")

APPS = [
    ("🎓","Decision Tree", "ระบบประเมินความเสี่ยงโรคหัวใจด้วย AI", "https://decml3-adx3tabpj73ztmp6hxqpj3.streamlit.app/"),
    ("🎓","SVM", "ระบบทำนายระดับผลการเรียนของนักเรียน", "https://qvwjfjgfsvdakparfs4kxj.streamlit.app/"),
    ("🎓","K-Means Clustering", "จัดกลุ่มข้อมูลแบบ Unsupervised Learning", "https://k-iris02-8xrmfg3hpfrw33cltivsjd.streamlit.app/"),
    ("🎓","K-Nearest Neighbors", "การทำนายข้อมูลโรคหัวใจ", "https://knnml2-eg7tdmdqfjyitklwl3lepy.streamlit.app/"),
    ("🎓","Regression", "วิเคราะห์และทำนายค่าต่อเนื่องด้วย Regression", "https://regression02-vjr6xgzvxbs6i4cqziwbxc.streamlit.app/"),
    ("🎓","Random Forest", "จำแนกประเภทข้อมูลด้วยการรวมกลุ่มต้นไม้ตัดสินใจ", "https://random-forest02-yu5jhfypeqqjuglqebaspj.streamlit.app/"),
]

cols = st.columns(3)
for i, (icon, title, desc, url) in enumerate(APPS):
    with cols[i % 3]:
        st.markdown(f"""
        <div class="card">
            <div>
                <div class="icon">{icon}</div>
                <h3>{title}</h3>
                <p>{desc}</p>
            </div>
            <a class="btn" href="{url}" target="_blank">เปิดแอป →</a>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<p style='text-align:center;color:#5a6b8c;margin-top:30px;'>Made with Streamlit · Machine Learning Projects</p>", unsafe_allow_html=True)