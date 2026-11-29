import streamlit as st

st.set_page_config(
    page_title="CareerPilot AI",
    page_icon="🚀",
    layout="wide"
)
# Professional UI Styling
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #101827 0%, #172554 100%);
        color: #F8FAFC;
    }

    [data-testid="stSidebar"] {
        background-color: #111827;
    }

    [data-testid="stSidebar"] * {
        color: #F8FAFC;
    }

    h1, h2, h3 {
        color: #93C5FD;
    }

    div[data-testid="stMetric"] {
        background-color: #1E293B;
        border: 1px solid #334155;
        padding: 18px;
        border-radius: 12px;
    }

    div.stButton > button {
        background-color: #2563EB;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 20px;
    }

    div.stButton > button:hover {
        background-color: #1D4ED8;
        color: white;
        border: 1px solid #60A5FA;
    }

    div[data-testid="stAlert"] {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown("""
<div style="text-align: center; padding: 15px 5px;">
    <h1 style="color: #60A5FA;">🚀</h1>
    <h2 style="color: white;">CareerPilot AI</h2>
    <p style="color: #93C5FD;">
        Your Personal Career Assistant
    </p>
    <hr style="border-color: #334155;">
</div>
""", unsafe_allow_html=True)

page = st.sidebar.selectbox(
    "Navigate",
    [
        "Dashboard",
        "Resume Analyzer",
        "Job Matcher",
        "Skill Gap Analyzer",
        "Career Roadmap",
        "AI Interview Preparation",
        "Project Summary"
    ]
)

# Dashboard
if page == "Dashboard":

    st.title("🚀 CareerPilot AI")
    st.subheader("Your AI-Powered Career Intelligence Platform")

    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #1D4ED8, #0F172A);
        padding: 30px;
        border-radius: 15px;
        border: 1px solid #60A5FA;
        margin-bottom: 25px;
    ">
        <h2 style="color: white;">Welcome to CareerPilot AI! 👋</h2>
        <p style="color: #DBEAFE; font-size: 17px;">
            Your personal career companion to analyze resumes,
            discover skill gaps, match job opportunities and
            prepare for your dream career.
        </p>
        <p style="color: #BFDBFE;">
            Learn. Improve. Prepare. Succeed. 🚀
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.header("📊 Your Career Dashboard")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Resume Score", "Not analyzed")

    with col2:
        st.metric("Skills Identified", "0")

    with col3:
        st.metric("Jobs Matched", "0")

    st.divider()

    st.header("🛠️ Explore Your Career Tools")
    st.write("Choose a tool to improve your career readiness.")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("📄 Resume Analyzer")
            st.write("Analyze your resume, identify skills and discover areas for improvement.")

        with st.container(border=True):
            st.subheader("🎯 Skill Gap Analyzer")
            st.write("Compare your current skills with your target career requirements.")

        with st.container(border=True):
            st.subheader("🎤 AI Interview Preparation")
            st.write("Practise interview questions and receive feedback on your answers.")

        with st.container(border=True):
            st.subheader("📋 Project Summary")
            st.write("Explore the purpose and features of CareerPilot AI.")

    with col2:
        with st.container(border=True):
            st.subheader("💼 Job Matcher")
            st.write("Compare your resume with job descriptions and find missing skills.")

        with st.container(border=True):
            st.subheader("🗺️ Career Roadmap")
            st.write("Follow a structured 12-week learning roadmap.")

    st.divider()

    st.header("🌟 Your Career Journey Starts Here")

    st.info(
        "Use CareerPilot AI regularly to understand your strengths, "
        "improve your technical skills and prepare for career opportunities."
    )

    st.caption("Developed as an AI & ML career guidance project.")
# Other pages
elif page == "Resume Analyzer":
    import re
    from pypdf import PdfReader

    st.title("📄 AI Resume Analyzer")
    st.write(
        "Upload your resume to analyze your skills, "
        "resume quality and career readiness."
    )

    uploaded_file = st.file_uploader(
        "Upload your resume (PDF)",
        type=["pdf"]
    )

    if uploaded_file is not None:

        reader = PdfReader(uploaded_file)
        resume_text = ""

        for pdf_page in reader.pages:
            resume_text += pdf_page.extract_text() or ""

        resume_lower = resume_text.lower()

        if not resume_text.strip():
            st.error(
                "No readable text found. Please upload a "
                "text-based PDF resume."
            )

        else:
            st.success("Resume uploaded and read successfully!")

            # Extracted Resume
            with st.expander("📄 View Extracted Resume Text"):
                st.text_area(
                    "Your Resume Content",
                    resume_text,
                    height=250
                )

            # Skill Detection
            st.divider()
            st.subheader("🎯 Skills Detected")

            skill_keywords = {
                "Python": ["python"],
                "Java": ["java"],
                "SQL": ["sql"],
                "Machine Learning": ["machine learning", "ml"],
                "Artificial Intelligence": [
                    "artificial intelligence", "ai"
                ],
                "Deep Learning": ["deep learning"],
                "Data Analysis": ["data analysis", "data analytics"],
                "Data Structures": [
                    "data structures", "data structure", "dsa"
                ],
                "HTML": ["html"],
                "CSS": ["css"],
                "JavaScript": ["javascript"],
                "C++": ["c++"],
                "C": ["c programming", "c language"],
                "TensorFlow": ["tensorflow"],
                "PyTorch": ["pytorch"],
                "Pandas": ["pandas"],
                "NumPy": ["numpy"],
                "Natural Language Processing": [
                    "natural language processing", "nlp"
                ],
                "Computer Vision": ["computer vision"],
                "Git": ["git", "github"],
                "Streamlit": ["streamlit"],
                "Flask": ["flask"],
                "Power BI": ["power bi"],
                "Excel": ["excel"]
            }

            detected_skills = []

            for skill, keywords in skill_keywords.items():
                if any(
                    re.search(
                        r"(?<!\w)" + re.escape(keyword) + r"(?!\w)",
                        resume_lower
                    )
                    for keyword in keywords
                ):
                    detected_skills.append(skill)

            if detected_skills:
                st.success(
                    f"{len(detected_skills)} skills detected!"
                )

                skill_columns = st.columns(2)

                for index, skill in enumerate(detected_skills):
                    with skill_columns[index % 2]:
                        st.write("✅", skill)

            else:
                st.warning("No matching skills detected.")

            # Resume Section Analysis
            st.divider()
            st.subheader("📋 Resume Section Analysis")

            resume_sections = {
                "Education": ["education", "academic"],
                "Experience": [
                    "experience", "work experience", "professional experience"
                ],
                "Projects": ["projects", "project"],
                "Skills": ["skills", "technical skills"],
                "Certifications": [
                    "certifications", "certification", "certificates"
                ],
                "Achievements": [
                    "achievements", "awards", "accomplishments"
                ]
            }

            found_sections = []
            missing_sections = []

            for section, keywords in resume_sections.items():
                if any(keyword in resume_lower for keyword in keywords):
                    found_sections.append(section)
                    st.success(f"✅ {section} section found")
                else:
                    missing_sections.append(section)
                    st.warning(f"⚠️ {section} section not detected")

            # Resume Score
            st.divider()
            st.subheader("📊 Resume Quality Score")

            score = 0

            # Skills: 25 points
            skill_score = min(len(detected_skills) * 2.5, 25)
            score += skill_score

            # Resume sections: 25 points
            section_score = len(found_sections) / 6 * 25
            score += section_score

            # Projects: 15 points
            project_score = (
                15 if "project" in resume_lower else 0
            )
            score += project_score

            # Experience or internship: 10 points
            experience_score = (
                10 if (
                    "experience" in resume_lower
                    or "internship" in resume_lower
                ) else 0
            )
            score += experience_score

            # Certifications: 10 points
            certification_score = (
                10 if (
                    "certification" in resume_lower
                    or "certificate" in resume_lower
                ) else 0
            )
            score += certification_score

            # Contact details: 10 points
            email_found = re.search(
                r"[\w.+-]+@[\w-]+\.[\w.-]+",
                resume_text
            )

            phone_found = re.search(
                r"(?:\+?\d[\d\s()-]{8,}\d)",
                resume_text
            )

            contact_score = 0

            if email_found:
                contact_score += 5

            if phone_found:
                contact_score += 5

            score += contact_score

            score = min(round(score), 100)

            st.progress(score / 100)

            st.metric("Resume Score", f"{score}/100")

            if score >= 80:
                st.success(
                    "Excellent! Your resume has a strong structure."
                )
            elif score >= 60:
                st.info(
                    "Good progress! A few improvements can strengthen "
                    "your resume."
                )
            else:
                st.warning(
                    "Your resume needs improvement. Follow the "
                    "recommendations below."
                )

            st.caption(
                "This is an estimated rule-based resume score, "
                "not an ATS or recruiter assessment."
            )

            # Score Breakdown
            st.subheader("📈 Score Breakdown")

            score_details = {
                "Skills": round(skill_score),
                "Resume Sections": round(section_score),
                "Projects": project_score,
                "Experience": experience_score,
                "Certifications": certification_score,
                "Contact Details": contact_score
            }

            for category, points in score_details.items():
                st.write(f"**{category}: {points} points**")

            # AI/ML Skill Gap Analysis
            st.divider()
            st.subheader("🎯 AI/ML Engineer Skill Gap Analysis")

            required_skills = [
                "Python",
                "Machine Learning",
                "Deep Learning",
                "SQL",
                "Artificial Intelligence",
                "Data Analysis",
                "TensorFlow",
                "Natural Language Processing",
                "Pandas",
                "NumPy",
                "Computer Vision"
            ]

            found_required = [
                skill for skill in required_skills
                if skill in detected_skills
            ]

            missing_skills = [
                skill for skill in required_skills
                if skill not in detected_skills
            ]

            st.write(
                f"Skills matched: {len(found_required)} "
                f"out of {len(required_skills)}"
            )

            st.progress(
                len(found_required) / len(required_skills)
            )

            for skill in required_skills:
                if skill in detected_skills:
                    st.success(f"✅ {skill} - Found")
                else:
                    st.warning(f"⚠️ {skill} - Missing")

            # Personalized Learning Recommendations
            st.divider()
            st.subheader("🎓 Personalized Learning Recommendations")

            learning_resources = {
                "Python": "Practise Python basics, functions, OOP and projects.",
                "Machine Learning": "Learn supervised and unsupervised learning.",
                "Deep Learning": "Study neural networks, CNNs and RNNs.",
                "SQL": "Practise SQL queries, joins and database management.",
                "Artificial Intelligence": "Study AI fundamentals and applications.",
                "Data Analysis": "Learn Pandas, NumPy and data visualization.",
                "TensorFlow": "Build and train neural network models.",
                "Natural Language Processing": "Learn text processing and NLP fundamentals.",
                "Pandas": "Practise data cleaning and manipulation using Pandas.",
                "NumPy": "Learn arrays, mathematical operations and numerical computing.",
                "Computer Vision": "Explore image processing and object detection."
            }

            if missing_skills:
                for skill in missing_skills:
                    st.write(f"📌 **{skill}**")
                    st.write(
                        learning_resources.get(
                            skill,
                            f"Study {skill} fundamentals and build a small project."
                        )
                    )
            else:
                st.success(
                    "You have all the listed AI/ML skills!"
                )

            # General Resume Improvement Tips
            st.divider()
            st.subheader("💡 Resume Improvement Tips")

            improvement_tips = []

            if not email_found:
                improvement_tips.append(
                    "Add a professional email address."
                )

            if not phone_found:
                improvement_tips.append(
                    "Add your contact number."
                )

            if "project" not in resume_lower:
                improvement_tips.append(
                    "Include practical projects with technologies used."
                )

            if "internship" not in resume_lower:
                improvement_tips.append(
                    "Include relevant internship or practical experience, if available."
                )

            if "achievement" not in resume_lower and "award" not in resume_lower:
                improvement_tips.append(
                    "Add relevant academic achievements and awards."
                )

            if not improvement_tips:
                st.success(
                    "Your resume includes the basic elements checked here!"
                )
            else:
                for tip in improvement_tips:
                    st.info("💡 " + tip)

elif page == "Job Matcher":
    import re
    from pypdf import PdfReader

    st.title("💼 Job Matcher")
    st.write(
        "Compare your resume with a job description "
        "to understand your job compatibility."
    )

    resume_file = st.file_uploader(
        "Upload your Resume (PDF)",
        type=["pdf"],
        key="job_resume"
    )

    job_description = st.text_area(
        "Paste the Job Description here:",
        height=200
    )

    if st.button("Match My Resume"):

        if resume_file and job_description.strip():

            reader = PdfReader(resume_file)
            resume_text = ""

            for page_content in reader.pages:
                resume_text += page_content.extract_text() or ""

            resume_lower = resume_text.lower()
            job_lower = job_description.lower()

            if not resume_text.strip():
                st.error(
                    "Could not extract text from your resume. "
                    "Please upload a readable PDF."
                )

            else:
                # Expanded skill database
                skill_keywords = {
                    "Python": ["python"],
                    "Java": ["java"],
                    "SQL": ["sql"],
                    "Machine Learning": ["machine learning"],
                    "Deep Learning": ["deep learning"],
                    "Artificial Intelligence": [
                        "artificial intelligence"
                    ],
                    "Data Analysis": ["data analysis", "data analytics"],
                    "TensorFlow": ["tensorflow"],
                    "Natural Language Processing": [
                        "natural language processing", "nlp"
                    ],
                    "HTML": ["html"],
                    "CSS": ["css"],
                    "JavaScript": ["javascript"],
                    "Data Structures": [
                        "data structures", "data structure", "dsa"
                    ],
                    "Pandas": ["pandas"],
                    "NumPy": ["numpy"],
                    "PyTorch": ["pytorch"],
                    "Computer Vision": ["computer vision"],
                    "Git": ["git", "github"],
                    "Streamlit": ["streamlit"],
                    "Flask": ["flask"],
                    "Power BI": ["power bi"],
                    "Excel": ["excel"],
                    "C++": ["c++"],
                    "AWS": ["aws", "amazon web services"],
                    "Docker": ["docker"],
                    "MongoDB": ["mongodb"],
                    "React": ["react"],
                    "Node.js": ["node.js", "nodejs"]
                }

                # Find skills required by the job
                required_skills = []

                for skill, keywords in skill_keywords.items():
                    if any(
                        re.search(
                            r"(?<!\w)" + re.escape(keyword) + r"(?!\w)",
                            job_lower
                        )
                        for keyword in keywords
                    ):
                        required_skills.append(skill)

                # Find matching and missing skills
                matched_skills = [
                    skill for skill in required_skills
                    if any(
                        re.search(
                            r"(?<!\w)" + re.escape(keyword) + r"(?!\w)",
                            resume_lower
                        )
                        for keyword in skill_keywords[skill]
                    )
                ]

                missing_skills = [
                    skill for skill in required_skills
                    if skill not in matched_skills
                ]

                # Calculate match percentage
                if required_skills:
                    match_percentage = (
                        len(matched_skills) / len(required_skills)
                    ) * 100
                else:
                    match_percentage = 0

                # Display results
                st.divider()
                st.subheader("📊 Job Compatibility Results")

                st.metric(
                    "Resume Match Percentage",
                    f"{match_percentage:.1f}%"
                )

                st.progress(match_percentage / 100)

                st.write(
                    f"**Required skills detected:** {len(required_skills)}"
                )

                st.write(
                    f"**Skills matched:** {len(matched_skills)}"
                )

                st.write(
                    f"**Skills missing:** {len(missing_skills)}"
                )

                if match_percentage >= 80:
                    st.success(
                        "Excellent match! Your resume covers most "
                        "of the detected job skills."
                    )
                elif match_percentage >= 50:
                    st.info(
                        "Moderate match. Improve the missing skills "
                        "to strengthen your application."
                    )
                elif required_skills:
                    st.warning(
                        "Your resume needs more relevant skills "
                        "for this job."
                    )
                else:
                    st.warning(
                        "No supported technical skills were detected "
                        "in the job description."
                    )

                # Matched skills
                st.divider()
                st.subheader("✅ Matched Skills")

                if matched_skills:
                    for skill in matched_skills:
                        st.success(skill)
                else:
                    st.write("No matching skills found.")

                # Missing skills
                st.subheader("❌ Missing Skills")

                if missing_skills:
                    for skill in missing_skills:
                        st.warning(skill)
                else:
                    st.success(
                        "Great! All detected required skills "
                        "are present in your resume."
                    )

                # Recommendations
                st.divider()
                st.subheader("🎯 Personalized Improvement Plan")

                if missing_skills:

                    recommendations = {
                        "Python": "Practise Python programming and build projects.",
                        "Java": "Study Java fundamentals and object-oriented programming.",
                        "SQL": "Practise SQL queries, joins and database operations.",
                        "Machine Learning": "Learn regression, classification and model evaluation.",
                        "Deep Learning": "Study neural networks and deep learning architectures.",
                        "Artificial Intelligence": "Strengthen your AI fundamentals.",
                        "Data Analysis": "Practise Pandas, NumPy and data visualization.",
                        "TensorFlow": "Build and train models using TensorFlow.",
                        "Natural Language Processing": "Learn text processing and NLP techniques.",
                        "HTML": "Practise creating structured web pages.",
                        "CSS": "Learn styling, layouts and responsive design.",
                        "JavaScript": "Practise JavaScript and interactive web development.",
                        "Data Structures": "Study arrays, linked lists, stacks and trees.",
                        "Pandas": "Practise data cleaning and manipulation.",
                        "NumPy": "Learn numerical computing and arrays.",
                        "PyTorch": "Build neural networks using PyTorch.",
                        "Computer Vision": "Explore image processing and object detection.",
                        "Git": "Practise version control using Git and GitHub.",
                        "Streamlit": "Build interactive Python applications.",
                        "Flask": "Learn Python web application development.",
                        "Power BI": "Create dashboards and data visualizations.",
                        "Excel": "Practise formulas, charts and data analysis.",
                        "C++": "Study C++ programming and problem-solving.",
                        "AWS": "Learn cloud computing fundamentals using AWS.",
                        "Docker": "Learn containerization and deployment.",
                        "MongoDB": "Practise NoSQL database operations.",
                        "React": "Build interactive interfaces using React.",
                        "Node.js": "Learn server-side JavaScript development."
                    }

                    for skill in missing_skills:
                        st.write(f"📌 **{skill}**")
                        st.write(recommendations[skill])

                else:
                    st.success(
                        "No missing skills from the detected skill list. "
                        "Continue building practical projects!"
                    )

                # Additional resume advice
                st.divider()
                st.subheader("💡 Application Tips")

                st.write(
                    "1. Highlight projects related to this job role."
                )
                st.write(
                    "2. Mention relevant technologies in your experience."
                )
                st.write(
                    "3. Include measurable achievements wherever possible."
                )
                st.write(
                    "4. Tailor your resume to the specific job description."
                )

                st.caption(
                    "Note: This is a rule-based skill matching estimate. "
                    "It does not evaluate experience, context, seniority, "
                    "or the actual quality of your projects."
                )

        else:
            st.warning(
                "Please upload your resume and paste a job description."
            )

elif page == "Skill Gap Analyzer":
    st.title("🎯 Skill Gap Analyzer")
    st.write(
        "Discover the skills you need to learn "
        "for your target career."
    )

    st.subheader("🎓 Select Your Target Career")

    target_role = st.selectbox(
        "Choose your career goal:",
        [
            "AI/ML Engineer",
            "Python Developer",
            "Data Scientist",
            "Data Analyst",
            "Web Developer",
            "Software Engineer"
        ]
    )

    career_skills = {
        "AI/ML Engineer": [
            "Python", "Machine Learning", "Deep Learning",
            "SQL", "Artificial Intelligence", "Data Analysis",
            "TensorFlow", "Natural Language Processing",
            "Pandas", "NumPy", "Computer Vision"
        ],

        "Python Developer": [
            "Python", "OOP", "Data Structures",
            "SQL", "Git", "Flask", "Django",
            "APIs", "Exception Handling", "Testing"
        ],

        "Data Scientist": [
            "Python", "Statistics", "Machine Learning",
            "SQL", "Pandas", "NumPy", "Data Visualization",
            "Deep Learning", "Data Cleaning", "Scikit-learn"
        ],

        "Data Analyst": [
            "SQL", "Excel", "Python", "Power BI",
            "Statistics", "Data Visualization", "Pandas",
            "Data Cleaning", "Dashboards", "Reporting"
        ],

        "Web Developer": [
            "HTML", "CSS", "JavaScript", "React",
            "Python", "APIs", "Git", "Responsive Design",
            "Node.js", "Database"
        ],

        "Software Engineer": [
            "Python", "Java", "Data Structures",
            "Algorithms", "OOP", "SQL", "Git",
            "Software Testing", "Problem Solving",
            "Database Management"
        ]
    }

    learning_guidance = {
        "Python": "Practise variables, loops, functions and OOP.",
        "Machine Learning": "Learn regression, classification and model evaluation.",
        "Deep Learning": "Study neural networks, CNNs and RNNs.",
        "SQL": "Practise SELECT, JOIN, GROUP BY and subqueries.",
        "Artificial Intelligence": "Learn AI fundamentals and real-world applications.",
        "Data Analysis": "Practise data cleaning and visualization.",
        "TensorFlow": "Build and train neural network models.",
        "Natural Language Processing": "Learn text processing and NLP fundamentals.",
        "Pandas": "Practise data manipulation and analysis.",
        "NumPy": "Learn arrays and numerical computing.",
        "Computer Vision": "Explore image processing and object detection.",
        "OOP": "Learn classes, objects, inheritance and polymorphism.",
        "Data Structures": "Study arrays, stacks, queues, linked lists and trees.",
        "Git": "Practise version control and GitHub.",
        "Flask": "Build simple Python web applications.",
        "Django": "Learn Django models, views and templates.",
        "APIs": "Understand REST APIs and HTTP requests.",
        "Exception Handling": "Practise try, except and finally.",
        "Testing": "Learn unit testing and debugging.",
        "Statistics": "Study probability, distributions and hypothesis testing.",
        "Data Visualization": "Create charts using Matplotlib and other tools.",
        "Scikit-learn": "Build machine learning models using Scikit-learn.",
        "Excel": "Practise formulas, charts and pivot tables.",
        "Power BI": "Create interactive dashboards.",
        "Data Cleaning": "Learn to handle missing values and duplicates.",
        "Dashboards": "Build useful dashboards for business data.",
        "Reporting": "Practise presenting data insights.",
        "HTML": "Learn page structure and semantic HTML.",
        "CSS": "Practise styling, layouts and responsive design.",
        "JavaScript": "Learn DOM manipulation and interactive web pages.",
        "React": "Build reusable components and React applications.",
        "Responsive Design": "Learn mobile-friendly website layouts.",
        "Node.js": "Learn server-side JavaScript.",
        "Database": "Understand database design and queries.",
        "Algorithms": "Practise searching, sorting and problem-solving.",
        "Java": "Study Java syntax, OOP and collections.",
        "Problem Solving": "Solve programming challenges regularly.",
        "Software Testing": "Learn test cases and software quality.",
        "Database Management": "Study relational databases and SQL."
    }

    st.divider()

    # Current skills input
    st.subheader("🧠 Enter Your Current Skills")

    st.write(
        "Enter the skills you already know, separated by commas."
    )

    current_skills_text = st.text_area(
        "Your current skills:",
        placeholder="Example: Python, Java, SQL, HTML",
        height=100
    )

    if st.button("Analyze My Skill Gap"):

        if not current_skills_text.strip():
            st.warning(
                "Please enter at least one current skill."
            )

        else:
            current_skills = [
                skill.strip().lower()
                for skill in current_skills_text.split(",")
                if skill.strip()
            ]

            required_skills = career_skills[target_role]

            matched_skills = [
                skill for skill in required_skills
                if skill.lower() in current_skills
            ]

            missing_skills = [
                skill for skill in required_skills
                if skill.lower() not in current_skills
            ]

            match_percentage = (
                len(matched_skills) / len(required_skills)
            ) * 100

            st.session_state.skill_gap_result = {
                "role": target_role,
                "matched": matched_skills,
                "missing": missing_skills,
                "percentage": match_percentage
            }

    # Display results
    if st.session_state.get("skill_gap_result"):

        result = st.session_state.skill_gap_result

        st.divider()
        st.subheader("📊 Your Skill Gap Results")

        st.write("**Target Career:**", result["role"])

        st.metric(
            "Career Skill Match",
            f"{result['percentage']:.1f}%"
        )

        st.progress(result["percentage"] / 100)

        st.write(
            f"✅ Skills you know: {len(result['matched'])}"
        )

        st.write(
            f"📚 Skills to learn: {len(result['missing'])}"
        )

        st.subheader("✅ Your Existing Skills")

        if result["matched"]:
            for skill in result["matched"]:
                st.success(skill)
        else:
            st.info("No matching skills entered yet.")

        st.subheader("📚 Skills You Need to Learn")

        if result["missing"]:
            for skill in result["missing"]:
                st.warning(skill)
        else:
            st.success(
                "Excellent! You have entered all the listed skills."
            )

        st.divider()
        st.subheader("🎓 Personalized Learning Recommendations")

        if result["missing"]:
            for skill in result["missing"]:
                st.write(f"**📌 {skill}**")
                st.write(
                    learning_guidance.get(
                        skill,
                        f"Study {skill} fundamentals and practise with projects."
                    )
                )
        else:
            st.success(
                "Focus on advanced topics and build practical projects."
            )

        st.divider()
        st.subheader("🚀 Your Next Steps")

        st.write("1. Focus on one missing skill at a time.")
        st.write("2. Learn the fundamentals using free resources.")
        st.write("3. Practise by writing code regularly.")
        st.write("4. Build a small project using each new skill.")
        st.write("5. Add completed projects to your resume.")

        st.caption(
            "This analysis uses the skills you enter and a "
            "predefined career skill list. It is a learning guide, "
            "not a professional job-readiness assessment."
        )

elif page == "Career Roadmap":
    st.title("🚀 Career Roadmap")
    st.write("Build your personalized career roadmap.")

    career = st.selectbox(
        "Choose your career goal:",
        ["AI/ML Engineer", "Python Developer", "Data Scientist", "Software Engineer"]
    )

    level = st.selectbox(
        "Select your current skill level:",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("Generate My Roadmap"):

        st.subheader(f"Your Roadmap to Become a {career}")

        if level == "Beginner":
            weeks = [
                ("Week 1-2", "Learn Python basics and programming fundamentals."),
                ("Week 3-4", "Practice Python problems and learn SQL."),
                ("Week 5-6", "Study Machine Learning fundamentals."),
                ("Week 7-8", "Learn NumPy, Pandas and Data Analysis."),
                ("Week 9-10", "Build a beginner-level project."),
                ("Week 11-12", "Build your portfolio and prepare for interviews.")
            ]

        elif level == "Intermediate":
            weeks = [
                ("Week 1-2", "Strengthen Python and SQL."),
                ("Week 3-4", "Learn advanced Machine Learning algorithms."),
                ("Week 5-6", "Study Deep Learning and Neural Networks."),
                ("Week 7-8", "Build an industry-oriented project."),
                ("Week 9-10", "Learn model deployment."),
                ("Week 11-12", "Prepare for technical interviews.")
            ]

        else:
            weeks = [
                ("Week 1-2", "Study advanced AI/ML concepts."),
                ("Week 3-4", "Explore NLP and advanced Deep Learning."),
                ("Week 5-6", "Work on an end-to-end AI project."),
                ("Week 7-8", "Learn cloud deployment and MLOps."),
                ("Week 9-10", "Contribute to open-source projects."),
                ("Week 11-12", "Prepare for advanced technical interviews.")
            ]

        for week, task in weeks:
            st.markdown(f"### {week}")
            st.write(task)

        st.success("Your 12-week career roadmap is ready!")

elif page == "AI Interview Preparation":

    st.title("🎤 AI Interview Preparation")
    st.write("Prepare for your dream job with personalized interview practice!")

    role = st.selectbox(
        "Select your target job role",
        [
            "AI/ML Engineer",
            "Python Developer",
            "Data Scientist",
            "Data Analyst",
            "Web Developer",
            "Software Engineer",
            "Other"
        ]
    )

    if role == "Other":
        custom_role = st.text_input("Enter your target job role")
        selected_role = custom_role.strip()
    else:
        selected_role = role

    level = st.selectbox(
        "Select difficulty level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    question_bank = {

        "AI/ML Engineer": {
            "Beginner": [
                "What is Artificial Intelligence?",
                "Explain Machine Learning with an example.",
                "What is supervised learning?",
                "What is the difference between AI and ML?",
                "Why is Python popular in AI development?"
            ],
            "Intermediate": [
                "Explain the difference between supervised and unsupervised learning.",
                "What is overfitting and how can you prevent it?",
                "Explain the working of a decision tree algorithm.",
                "How do you evaluate a machine learning model?",
                "What is feature engineering and why is it important?"
            ],
            "Advanced": [
                "How would you design an end-to-end machine learning system?",
                "Explain regularization techniques in machine learning.",
                "How would you handle an imbalanced dataset?",
                "How would you monitor model performance after deployment?",
                "How would you optimize a deep learning model?"
            ]
        },

        "Python Developer": {
            "Beginner": [
                "What is Python and why is it popular?",
                "Explain lists and tuples in Python.",
                "What are functions in Python?",
                "What is object-oriented programming?",
                "Explain exception handling in Python."
            ],
            "Intermediate": [
                "Explain decorators in Python.",
                "What is the difference between shallow copy and deep copy?",
                "Explain inheritance and polymorphism.",
                "What are generators in Python?",
                "How do you manage exceptions in a large application?"
            ],
            "Advanced": [
                "Explain Python memory management.",
                "How does multithreading differ from multiprocessing?",
                "How would you optimize a slow Python application?",
                "Explain asynchronous programming in Python.",
                "How would you design a scalable Python backend?"
            ]
        },

        "Data Scientist": {
            "Beginner": [
                "What is Data Science?",
                "What is the difference between mean and median?",
                "What is Pandas used for?",
                "Why is data visualization important?",
                "What is the purpose of data cleaning?"
            ],
            "Intermediate": [
                "Explain the complete data science workflow.",
                "How do you handle missing values in a dataset?",
                "Explain correlation and covariance.",
                "What is hypothesis testing?",
                "How do you select features for a model?"
            ],
            "Advanced": [
                "How would you build a predictive analytics solution?",
                "Explain bias-variance tradeoff.",
                "How would you handle high-dimensional data?",
                "Explain cross-validation and its importance.",
                "How would you communicate complex findings to business teams?"
            ]
        },

        "Data Analyst": {
            "Beginner": [
                "What does a Data Analyst do?",
                "What is SQL?",
                "What is data cleaning?",
                "What are pivot tables in Excel?",
                "What is a dashboard?"
            ],
            "Intermediate": [
                "Explain SQL joins with examples.",
                "What is the difference between WHERE and HAVING?",
                "How do you identify trends in a dataset?",
                "Explain the use of GROUP BY in SQL.",
                "How would you handle duplicate records?"
            ],
            "Advanced": [
                "How would you design a business intelligence dashboard?",
                "How would you analyze a sudden drop in sales?",
                "Explain window functions in SQL.",
                "How would you validate the accuracy of business data?",
                "How would you present data-driven recommendations to management?"
            ]
        },

        "Web Developer": {
            "Beginner": [
                "What is HTML?",
                "What is CSS?",
                "What is JavaScript?",
                "What is the difference between frontend and backend?",
                "What is responsive web design?"
            ],
            "Intermediate": [
                "Explain the DOM in JavaScript.",
                "What is the difference between Flexbox and Grid?",
                "What are REST APIs?",
                "Explain asynchronous JavaScript.",
                "How do you validate a form?"
            ],
            "Advanced": [
                "How would you improve website performance?",
                "Explain client-side and server-side rendering.",
                "How would you secure a web application?",
                "How would you design a scalable web application?",
                "How do you optimize a website for accessibility?"
            ]
        },

        "Software Engineer": {
            "Beginner": [
                "What is software engineering?",
                "What is a data structure?",
                "What is an algorithm?",
                "Explain object-oriented programming.",
                "What is software testing?"
            ],
            "Intermediate": [
                "Explain the difference between a stack and a queue.",
                "What are the four pillars of OOP?",
                "Explain time and space complexity.",
                "What is version control and why is Git used?",
                "Explain the software development life cycle."
            ],
            "Advanced": [
                "How would you design a scalable software system?",
                "Explain common software design patterns.",
                "How would you debug a production issue?",
                "Explain database indexing and optimization.",
                "How would you improve application reliability?"
            ]
        }
    }

    common_questions = {
        "Beginner": [
            "Introduce yourself and explain your technical interests.",
            "Describe a project you have completed."
        ],
        "Intermediate": [
            "Describe a technical challenge you faced and how you solved it.",
            "How do you keep improving your technical skills?"
        ],
        "Advanced": [
            "Describe a complex technical problem and your approach to solving it.",
            "How would you make technical decisions when requirements are unclear?"
        ]
    }

    if st.button("Generate Interview Questions"):

        if selected_role:

            if selected_role in question_bank:
                questions = question_bank[selected_role][level]
            else:
                questions = [
                    f"What are the main responsibilities of a {selected_role}?",
                    f"What technical skills are important for a {selected_role}?",
                    f"Explain an important concept related to {selected_role}.",
                    f"What challenges can a {selected_role} face?",
                    f"How would you solve a real-world problem as a {selected_role}?"
                ]

            questions = questions + common_questions[level]

            st.session_state.interview_questions = questions
            st.session_state.interview_role = selected_role
            st.session_state.interview_level = level
            st.session_state.interview_evaluation = None

        else:
            st.warning("Please enter your target job role.")

    if "interview_questions" in st.session_state:

        questions = st.session_state.interview_questions
        saved_role = st.session_state.interview_role
        saved_level = st.session_state.interview_level

        st.divider()
        st.subheader("📋 Your Personalized Interview Questions")

        st.write(f"**Target Role:** {saved_role}")
        st.write(f"**Difficulty:** {saved_level}")

        for i, question in enumerate(questions):

            st.write(f"**Question {i + 1}:** {question}")

            with st.expander("View Answer Guidance"):

                st.write(
                    "A good answer should include:"
                )

                if saved_role == "AI/ML Engineer":
                    st.write(
                        "- Relevant AI and machine learning concepts."
                        "\n- A practical example."
                        "\n- Algorithms, data and model performance where relevant."
                    )

                elif saved_role == "Python Developer":
                    st.write(
                        "- A clear explanation of the Python concept."
                        "\n- Correct terminology."
                        "\n- A small practical coding example."
                    )

                elif saved_role == "Data Scientist":
                    st.write(
                        "- Data analysis concepts."
                        "\n- Statistical reasoning."
                        "\n- A practical example using data."
                    )

                elif saved_role == "Data Analyst":
                    st.write(
                        "- Data interpretation."
                        "\n- Relevant SQL or Excel concepts."
                        "\n- Business insights and examples."
                    )

                elif saved_role == "Web Developer":
                    st.write(
                        "- Relevant web technologies."
                        "\n- How the technology works."
                        "\n- A practical website example."
                    )

                elif saved_role == "Software Engineer":
                    st.write(
                        "- Programming fundamentals."
                        "\n- Algorithms and data structures where relevant."
                        "\n- A practical software development example."
                    )

                else:
                    st.write(
                        "- A clear explanation of the concept."
                        "\n- Relevant technical knowledge."
                        "\n- A practical example."
                    )

        st.divider()
        st.subheader("💡 Interview Preparation Tips")

        if saved_level == "Beginner":
            tips = [
                "Understand fundamental technical concepts.",
                "Practise explaining concepts in simple English.",
                "Prepare your self-introduction.",
                "Learn to explain your academic projects.",
                "Practise basic coding questions."
            ]

        elif saved_level == "Intermediate":
            tips = [
                "Practise technical problem-solving.",
                "Understand algorithms and their applications.",
                "Prepare detailed project explanations.",
                "Practise scenario-based questions.",
                "Improve your communication skills."
            ]

        else:
            tips = [
                "Study advanced technical concepts.",
                "Practise system design questions.",
                "Understand performance optimization.",
                "Prepare real-world problem-solving examples.",
                "Practise explaining technical decisions."
            ]

        for tip in tips:
            st.write("✅", tip)

        st.divider()
        st.subheader("🎤 Mock Interview Mode")

        st.write("Choose a question and practise answering it.")

        mock_question = st.selectbox(
            "Choose an interview question",
            questions,
            key="mock_interview_question"
        )

        user_answer = st.text_area(
            "Type your interview answer",
            placeholder="Write your answer here...",
            key="mock_interview_answer"
        )

        if st.button("Submit My Answer"):

            if user_answer.strip():

                answer_lower = user_answer.lower()
                words = user_answer.split()
                word_count = len(words)

                # Role-specific technical keywords
                role_keywords = {
                    "AI/ML Engineer": [
                        "artificial intelligence", "machine learning",
                        "model", "data", "algorithm", "training",
                        "prediction", "accuracy", "python", "dataset",
                        "deep learning", "neural network"
                    ],
                    "Python Developer": [
                        "python", "function", "class", "object",
                        "list", "tuple", "dictionary", "exception",
                        "loop", "module", "library", "programming"
                    ],
                    "Data Scientist": [
                        "data", "analysis", "statistics", "pandas",
                        "model", "visualization", "prediction",
                        "dataset", "feature", "machine learning"
                    ],
                    "Data Analyst": [
                        "sql", "data", "excel", "dashboard",
                        "query", "analysis", "report", "table",
                        "visualization", "business"
                    ],
                    "Web Developer": [
                        "html", "css", "javascript", "frontend",
                        "backend", "responsive", "website",
                        "api", "browser", "design"
                    ],
                    "Software Engineer": [
                        "software", "algorithm", "data structure",
                        "programming", "testing", "debugging",
                        "database", "oop", "design", "code"
                    ]
                }

                keywords = role_keywords.get(
                    saved_role,
                    ["project", "technology", "problem",
                     "solution", "programming", "development"]
                )

                matched = [
                    word for word in keywords
                    if word in answer_lower
                ]

                missing = [
                    word for word in keywords
                    if word not in answer_lower
                ]

                # Check answer structure
                definition_phrases = [
                    " is a ", " refers to ", " means ",
                    " defined as ", " is the process "
                ]

                explanation_phrases = [
                    "works", "using", "through", "process",
                    "because", "helps", "allows", "enables",
                    "learns", "trained"
                ]

                example_phrases = [
                    "for example", "such as", "for instance",
                    "e.g.", "in real life"
                ]

                conclusion_phrases = [
                    "in conclusion", "overall", "therefore",
                    "thus", "to conclude", "in simple words"
                ]

                has_definition = any(
                    phrase in answer_lower
                    for phrase in definition_phrases
                )

                has_explanation = any(
                    phrase in answer_lower
                    for phrase in explanation_phrases
                )

                has_example = any(
                    phrase in answer_lower
                    for phrase in example_phrases
                )

                has_conclusion = any(
                    phrase in answer_lower
                    for phrase in conclusion_phrases
                )

                # Calculate score out of 10
                structure_score = sum([
                    has_definition,
                    has_explanation,
                    has_example,
                    has_conclusion
                ])

                relevance_score = min(
                    len(matched) / 5 * 3, 3
                )

                detail_score = min(
                    word_count / 60 * 2, 2
                )

                clarity_score = 1 if word_count >= 30 else 0

                score = round(
                    structure_score +
                    relevance_score +
                    detail_score +
                    clarity_score,
                    1
                )

                score = min(score, 10)

                # Prepare strengths and improvements
                strengths = []
                improvements = []

                if has_definition:
                    strengths.append("Clear definition")

                if has_explanation:
                    strengths.append("Concept explanation")

                if has_example:
                    strengths.append("Practical example")

                if has_conclusion:
                    strengths.append("Conclusion")

                if len(matched) >= 3:
                    strengths.append("Relevant technical keywords")

                if not has_definition:
                    improvements.append("Start with a clear definition")

                if not has_explanation:
                    improvements.append("Explain how the concept works")

                if not has_example:
                    improvements.append("Include a practical example")

                if not has_conclusion:
                    improvements.append("Add a short conclusion")

                if len(matched) < 3:
                    improvements.append("Include more relevant technical terms")

                if word_count < 30:
                    improvements.append("Explain your answer in more detail")

                st.session_state.interview_evaluation = {
                    "score": score,
                    "matched": matched,
                    "missing": missing,
                    "question": mock_question,
                    "strengths": strengths,
                    "improvements": improvements,
                    "word_count": word_count
                }

            else:
                st.warning("Please enter your answer first.")

        # Display evaluation
        if st.session_state.get("interview_evaluation"):

            evaluation = st.session_state.interview_evaluation

            st.divider()
            st.subheader("📊 Your Answer Evaluation")

            st.write("**Question:**", evaluation["question"])

            st.metric(
                "Practice Score",
                f"{evaluation['score']}/10"
            )

            st.caption(
                "This is a rule-based practice estimate. "
                "It checks answer structure, keywords and length, "
                "not the actual meaning or correctness of your answer."
            )

            st.write("### ✅ Your Strengths")

            if evaluation["strengths"]:
                for item in evaluation["strengths"]:
                    st.success(item)
            else:
                st.write("Keep practising to build your answer.")

            st.write("### 📝 Areas to Improve")

            if evaluation["improvements"]:
                for item in evaluation["improvements"]:
                    st.info(item)
            else:
                st.success("You included all the checked answer elements!")

            st.write("### 🔍 Relevant Technical Keywords Found")

            st.write(
                ", ".join(evaluation["matched"])
                if evaluation["matched"]
                else "No matching keywords found."
            )

            st.write("### 📚 Additional Topics to Explore")

            st.write(
                ", ".join(evaluation["missing"])
                if evaluation["missing"]
                else "You included all the listed role-related keywords!"
            )

            st.write(
                "**Answer length:**",
                evaluation["word_count"],
                "words"
            )

            if evaluation["score"] >= 8:
                st.success("Excellent effort! Keep practising.")
            elif evaluation["score"] >= 5:
                st.info("Good start! Work on the improvement points above.")
            else:
                st.warning(
                    "Keep learning the concepts and practise "
                    "structuring your answers."
                )

elif page == "Project Summary":
    st.title("🚀 CareerPilot AI - Project Summary")

    st.write("Your AI-powered career guidance platform.")

    st.subheader("✨ Project Features")

    st.success("📄 Resume Analyzer")
    st.success("💼 Job Matcher")
    st.success("🎯 Skill Gap Analyzer")
    st.success("🗺️ Career Roadmap")
    st.success("🎤 AI Interview Preparation")

    st.divider()

    st.subheader("🎯 Project Goal")
    st.write(
            "CareerPilot AI helps students analyze resumes, "
            "find suitable jobs, identify missing skills, "
            "plan their careers and prepare for interviews."
        )
st.divider()
st.write("👩‍💻 Developed by: Aisha Jabeen")
st.write("🎓 B.Tech – Artificial Intelligence & Machine Learning")
st.caption("CareerPilot AI | Your Career, Your Future 🚀")
st.balloons()            

        