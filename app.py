
import streamlit as st
from pathlib import Path

# PAGE SETTINGS
st.set_page_config(
    page_title="Priyanshu | Portfolio",
    page_icon="💻",
    layout="wide"
)

# FILE PATHS
BASE_DIR = Path(__file__).parent

# CUSTOM DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #10111b;
    color: white;
}
h1, h2, h3 {
    color: white;
}
.hero {
    background: linear-gradient(135deg, #29204b, #17182b);
    padding: 35px;
    border-radius: 20px;
    text-align: center;
    border: 1px solid #6845a5;
}
.hero h1 {
    color: #c5a3ff;
    font-size: 40px;
}
.project {
    background: #202132;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #41415b;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR
st.sidebar.title("Priyanshu's Portfolio")
st.sidebar.write("Python Developer | Data Analyst")

page = st.sidebar.radio(
    "Navigate",
    ["Home", "About Me", "Skills", "Projects",
     "Internship", "Education", "Certificates", "Contact"]
)

# HOME
if page == "Home":

    col1, col2 = st.columns([1, 2])

    with col1:
        photo = BASE_DIR / "priyanshu.jpg.jpeg"

        if photo.exists():
            st.image(str(photo), width=250)
        else:
            st.warning("Profile photo not found.")

    with col2:
        st.title("Priyanshu Raj Tiwari")
        st.subheader("Python Developer | Data Analyst")

        st.write("""
        BCA Student at Galgotias University.

        Interested in Python, Data Analysis
        and Machine Learning.

        I enjoy solving problems, analysing data
        and developing practical projects.
        """)

        st.markdown("""
        [LinkedIn](https://www.linkedin.com/in/priyanshu-raj-tiwari-26083a328/)
        |
        [GitHub](https://github.com/priyanshu9118)
        """)

        cv = BASE_DIR / "Priyanshu Cv pdf.pdf"

        if cv.exists():
            st.download_button(
                "📄 Download My CV",
                data=cv.read_bytes(),
                file_name="Priyanshu_CV.pdf",
                mime="application/pdf"
            )
        else:
            st.warning("CV file not found. Check the filename.")

    st.divider()
    st.subheader("Welcome to My Portfolio")

    c1, c2, c3 = st.columns(3)
    c1.metric("Education", "BCA")
    c2.metric("Main Skills", "Python & SQL")
    c3.metric("Internship", "Code Alpha")

# ABOUT ME
elif page == "About Me":

    st.title("About Me")

    st.write("""
    Hello! My name is Priyanshu Raj Tiwari.

    I am pursuing my Bachelor of Computer Applications
    (BCA) at Galgotias University.

    I have an interest in Python programming,
    Data Analysis and Machine Learning.

    I enjoy understanding problems, analysing data
    and creating useful solutions.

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
        A machine learning project that analyses
        applicant information and predicts credit risk.

        <b>Technology:</b> Python, Pandas, NumPy,
        Scikit-learn
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="project">
        <h3>📊 Customer Churn Prediction</h3>
        An analytics project focused on understanding
        customer behaviour and predicting customer churn.

        <b>Technology:</b> Python, Machine Learning,
        Data Analysis
        </div>
        """, unsafe_allow_html=True)

# INTERNSHIP
elif page == "Internship":

    st.title("Internship Experience")
    st.subheader("Code Alpha")

    st.write("**Role:** Data Analysis Intern")
    st.write("**Duration:** November 2026")

    st.write("""
    Completed a virtual internship in Data Analytics.

    Developed practical understanding of data analysis,
    working with information and improving technical skills.
    """)

# EDUCATION
elif page == "Education":

    st.title("Education")

    st.subheader("Galgotias University")
    st.write("Bachelor of Computer Applications (BCA)")
    st.write("Currently pursuing 3rd year")

    st.divider()

    st.subheader("12th Standard")
    st.write("CBSE Board")

    st.subheader("10th Standard")
    st.write("UP Board")

# CERTIFICATES
elif page == "Certificates":

    st.title("🏆 My Certifications")
    st.write("My professional certificates and achievements.")

    certificates = [
        {
            "name": "Oracle Academy",
            "course": "Database Programming with SQL",
            "file": "oracle_database_programming_with_SQL.jpg.webp.jpeg"
        },
        {
            "name": "Cisco Networking Academy",
            "course": "Network Security",
            "file": "cisco_computer_network.jpg.webp.jpeg"
        },
        {
            "name": "Infosys Springboard",
            "course": "Angular",
            "file": "infosys_angular.jpg.webp.jpeg"
        },
        {
            "name": "Infosys Springboard",
            "course": "Introduction to Business Intelligence",
            "file": "infosys_BI.jpg.webp.jpeg"
        },
        {
            "name": "Code Alpha",
            "course": "Data Analytics Virtual Internship",
            "file": "code_alpha.jpg.webp.jpeg"
        }
    ]

    for i in range(0, len(certificates), 2):

        cols = st.columns(2)

        for j, col in enumerate(cols):

            index = i + j

            if index < len(certificates):

                cert = certificates[index]
                cert_path = BASE_DIR / "certificates" / cert["file"]

                with col:

                    st.subheader(cert["name"])
                    st.write(cert["course"])

                    if cert_path.exists():

                        image_data = cert_path.read_bytes()

                        st.image(
                            image_data,
                            use_container_width=True
                        )

                        st.download_button(
                            "📥 Download Certificate",
                            data=image_data,
                            file_name=cert["file"],
                            mime="image/jpeg",
                            key=f"cert_{index}"
                        )

                    else:
                        st.error(
                            f"File not found: {cert['file']}"
                        )

                    st.divider()

# CONTACT
elif page == "Contact":

    st.title("Contact Me")

    st.write("""
    I am interested in internships, entry-level
    opportunities and learning new technologies.
    """)

    st.write("📞 Phone: 9118435914")
    st.write("📧 Email: priyanshutiwari9118@gmail.com")

    st.markdown("""
    💼 [LinkedIn](https://www.linkedin.com/in/priyanshu-raj-tiwari-26083a328/)

    💻 [GitHub](https://github.com/priyanshu9118)

    [Contact Me via Email](mailto:priyanshutiwari9118@gmail.com)
    """)

# FOOTER
st.divider()
st.caption("© 2026 Priyanshu Raj Tiwari | Personal Portfolio")
cv = BASE_DIR / "Priyanshu_CV.pdf"

if cv.exists():
    st.download_button(
        label="📄 Download My CV",
        data=cv.read_bytes(),
        file_name="Priyanshu_Raj_Tiwari_CV.pdf",
        mime="application/pdf"
    )
else:
    st.error("CV file not found!")
