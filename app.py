
import streamlit as st

# PAGE SETTINGS
st.set_page_config(
    page_title="Priyanshu | Portfolio",
    page_icon="💻",
    layout="wide"
)

# CUSTOM DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #10111b;
    color: white;
}
h1, h2, h3 {
    color: #ffffff;
}
.hero {
    background: linear-gradient(135deg, #29204b, #17182b);
    padding: 40px;
    border-radius: 20px;
    text-align: center;
    border: 1px solid #6845a5;
}
.hero h1 {
    color: #c5a3ff;
    font-size: 42px;
}
.hero p {
    font-size: 18px;
    color: #dddded;
}
.project {
    background: #202132;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #41415b;
    min-height: 170px;
}
.tag {
    background: #30264c;
    padding: 8px 13px;
    border-radius: 15px;
    display: inline-block;
    margin: 5px;
    color: #d8c4ff;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR
st.sidebar.title("Priyanshu's Portfolio")
st.sidebar.write("Python Developer | Data Analyst")
page = st.sidebar.radio(
    "Navigate",
    ["Home", "About Me", "Skills", "Projects",
     "Internship", "Education", "Contact"]
)

# HOME
if page == "Home":
    st.markdown("""
    <div class="hero">
        <h1>Hi, I'm Priyanshu Raj Tiwari 👋</h1>
        <p>Python Developer | Data Analyst</p>
        <p>Building practical solutions through
        Python, Data Analysis and Machine Learning.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.subheader("Welcome to My Portfolio")
    st.write(
        "I am a BCA student interested in Python development, "
        "data analysis and machine learning. "
        "I enjoy learning new technologies and working "
        "on practical projects."
    )

    c1, c2, c3 = st.columns(3)
    c1.metric("Education", "BCA")
    c2.metric("Main Skills", "Python & SQL")
    c3.metric("Internship", "Code Alpha")

    st.info("Explore the sidebar to know more about me.")

# ABOUT
elif page == "About Me":
    st.title("About Me")
    st.write("""
    Hello! My name is Priyanshu Raj Tiwari.

    I am currently pursuing my Bachelor of Computer
    Applications (BCA) at Galgotias University.

    I have an interest in Python programming, Data Analysis
    and Machine Learning. I like understanding problems,
    analysing data and creating useful solutions.

    I am continuously improving my technical skills
    through learning, internships and projects.

    My career goal is to start my professional journey
    in the IT industry and grow as a technology professional.
    """)

# SKILLS
elif page == "Skills":
    st.title("My Technical Skills")

    st.subheader("Programming Languages")
    st.write("🐍 Python")
    st.write("☕ Java")
    st.write("🌐 HTML")

    st.subheader("Database")
    st.write("🗄️ SQL")

    st.subheader("Data Analysis & Machine Learning")
    st.write("Pandas | NumPy | Matplotlib")
    st.write("Seaborn | Scikit-learn")

    st.subheader("Other Skills")
    st.write("Data Cleaning | Data Visualization")
    st.write("Problem Solving | Communication")

# PROJECTS
elif page == "Projects":
    st.title("My Projects")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="project">
        <h3>💳 AI Credit Risk Scoring</h3>
        <p>A machine learning project that analyses
        applicant information and predicts credit
        default risk.</p>
        <b>Technology:</b> Python, Pandas, NumPy,
        Scikit-learn
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="project">
        <h3>📊 Customer Churn Prediction</h3>
        <p>A proposed analytics project focused on
        understanding customer behaviour and
        predicting customer churn.</p>
        <b>Technology:</b> Python, Machine Learning,
        Data Analysis
        </div>
        """, unsafe_allow_html=True)

    st.caption(
        "Add your actual GitHub project links and "
        "screenshots here when available."
    )

# INTERNSHIP
elif page == "Internship":
    st.title("Internship Experience")

    st.subheader("Code Alpha")
    st.write("**Role:** Data Analysis Intern")
    st.write("""
    During my internship, I worked on developing
    my understanding of data analysis and practical
    technical skills.

    I am gaining experience in working with data,
    analysing information and learning industry practices.
    """)
    st.write("**Area:** Data Analysis")

# EDUCATION
elif page == "Education":
    st.title("Education")

    st.subheader("Galgotias University")
    st.write("Bachelor of Computer Applications (BCA)")
    st.write("Currently pursuing 3rd year")

    st.divider()

    st.subheader("12th Standard")
    st.write("CBSE Board | 2023–2024")

    st.subheader("10th Standard")
    st.write("UP Board | 2020–2021")

# CONTACT
elif page == "Contact":
    st.title("9118435914")

    st.write(
        "I am interested in internships, entry-level "
        "opportunities and learning new technologies."
    )

    st.write("📧 Email: priyanshutiwari9118@gmail.com")
    st.write("💼 LinkedIn: https://www.linkedin.com/in/priyanshu-raj-tiwari-26083a328/")
    st.write("💻 GitHub: https://github.com/priyanshu9118")

    st.markdown(
        "[Contact Me via Email](mailto:priyanshutiwari9118@gmail.com)"
    )

# FOOTER
st.divider()
st.caption("© 2026 Priyanshu Raj Tiwari | Personal Portfolio")
