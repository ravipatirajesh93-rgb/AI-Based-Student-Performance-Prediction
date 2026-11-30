
import streamlit as st
import pandas as pd
import pickle
import matplotlib.pyplot as plt
import os

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)

# BLACK DASHBOARD THEME
st.markdown("""
<style>
    .stApp {
        background-color: #080808;
        color: #ffffff;
    }

    [data-testid="stHeader"] {
        background-color: #080808;
    }

    [data-testid="stSidebar"] {
        background-color: #151515;
    }

    [data-testid="stMetric"] {
        background-color: #1c1c1c;
        border: 1px solid #333333;
        padding: 20px;
        border-radius: 12px;
    }

    [data-testid="stMetricLabel"] {
        color: #bbbbbb;
    }

    [data-testid="stMetricValue"] {
        color: #ffffff;
    }

    h1, h2, h3 {
        color: #ffffff !important;
    }

    p, label {
        color: #dddddd;
    }

    .stButton button {
        background-color: #2563eb;
        color: white;
        border-radius: 8px;
        border: none;
        font-weight: bold;
    }

    .stButton button:hover {
        background-color: #1d4ed8;
        color: white;
    }

    [data-testid="stDataFrame"] {
        background-color: #1c1c1c;
    }
</style>
""", unsafe_allow_html=True)

# HEADER
st.title("🎓 AI-Based Student Performance Prediction System")

st.write(
    "An intelligent academic performance prediction "
    "and student analytics dashboard."
)

st.divider()

# LOAD MODEL
@st.cache_resource
def load_model():
    with open("student_model.pkl", "rb") as file:
        return pickle.load(file)

if not os.path.exists("student_model.pkl"):
    st.error("Model not found. Run train_model.py first.")
    st.stop()

model = load_model()

# SIDEBAR
st.sidebar.title("🎓 Student Portal")
st.sidebar.subheader("Enter Student Information")

study_hours = st.sidebar.slider("Daily Study Hours", 1, 12, 5)
attendance = st.sidebar.slider("Attendance (%)", 0, 100, 75)
previous_marks = st.sidebar.slider("Previous Marks", 0, 100, 65)
assignments = st.sidebar.slider("Assignments Completed", 0, 10, 7)
sleep_hours = st.sidebar.slider("Sleep Hours", 1, 12, 7)

# PREDICTION
if st.sidebar.button("🔍 Predict Performance"):

    input_values = [[
        study_hours,
        attendance,
        previous_marks,
        assignments,
        sleep_hours
    ]]

    prediction = model.predict(input_values)[0]
    probabilities = model.predict_proba(input_values)[0]

    st.subheader("📊 Prediction Result")

    if prediction == "Pass":
        st.success("🎉 Student is predicted to PASS!")
    else:
        st.error("⚠️ Student is at risk of FAILING.")

    st.metric(
        "Prediction Confidence",
        f"{max(probabilities) * 100:.2f}%"
    )

    # STUDENT INFORMATION DASHBOARD
    st.divider()
    st.subheader("👨‍🎓 Student Information Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("📚 Study Hours", f"{study_hours} hrs/day")
    col2.metric("📅 Attendance", f"{attendance}%")
    col3.metric("📝 Previous Marks", f"{previous_marks}/100")

    col4, col5 = st.columns(2)

    col4.metric("📖 Assignments", f"{assignments}/10")
    col5.metric("😴 Sleep Hours", f"{sleep_hours} hrs/day")

    # RECOMMENDATIONS
    st.divider()
    st.subheader("💡 Student Recommendations")

    recommendations = []

    if study_hours < 5:
        recommendations.append("Increase daily study hours.")

    if attendance < 75:
        recommendations.append("Improve classroom attendance.")

    if previous_marks < 40:
        recommendations.append("Focus on improving previous marks.")

    if assignments < 5:
        recommendations.append("Complete assignments regularly.")

    if sleep_hours < 6:
        recommendations.append("Maintain a healthy sleep schedule.")

    if recommendations:
        for item in recommendations:
            st.warning("📌 " + item)
    else:
        st.info("Maintain your current study habits!")

st.divider()

# DATASET ANALYSIS
st.header("📊 Student Dataset Analysis")

if os.path.exists("students.csv"):

    data = pd.read_csv("students.csv")

    # SUMMARY CARDS
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Students", len(data))

    col2.metric(
        "Average Marks",
        round(data["Final_Marks"].mean(), 2)
    )

    col3.metric(
        "Pass Percentage",
        f"{data['Result'].eq('Pass').mean() * 100:.1f}%"
    )

    # MARKS DISTRIBUTION
    st.subheader("📈 Marks Distribution")

    fig1, ax1 = plt.subplots()
    fig1.patch.set_facecolor("#1c1c1c")
    ax1.set_facecolor("#1c1c1c")

    ax1.hist(data["Final_Marks"], bins=15, edgecolor="white")
    ax1.set_xlabel("Final Marks", color="white")
    ax1.set_ylabel("Number of Students", color="white")
    ax1.set_title("Student Marks Distribution", color="white")
    ax1.tick_params(colors="white")

    for spine in ax1.spines.values():
        spine.set_color("#777777")

    st.pyplot(fig1)
    plt.close(fig1)

    # PASS VS FAIL
    st.subheader("📊 Pass vs Fail Distribution")

    result_counts = data["Result"].value_counts().reindex(
        ["Pass", "Fail"], fill_value=0
    )

    fig2, ax2 = plt.subplots()
    fig2.patch.set_facecolor("#1c1c1c")
    ax2.set_facecolor("#1c1c1c")

    ax2.bar(
        result_counts.index,
        result_counts.values,
        color=["#22c55e", "#ef4444"],
        edgecolor="white"
    )

    ax2.set_xlabel("Student Result", color="white")
    ax2.set_ylabel("Number of Students", color="white")
    ax2.set_title("Pass vs Fail Student Count", color="white")
    ax2.tick_params(colors="white")

    for spine in ax2.spines.values():
        spine.set_color("#777777")

    st.pyplot(fig2)
    plt.close(fig2)

    # STUDY HOURS VS MARKS
    st.subheader("📚 Study Hours vs Final Marks")

    fig3, ax3 = plt.subplots()
    fig3.patch.set_facecolor("#1c1c1c")
    ax3.set_facecolor("#1c1c1c")

    ax3.scatter(
        data["Study_Hours"],
        data["Final_Marks"],
        color="#38bdf8",
        alpha=0.7
    )

    ax3.set_xlabel("Study Hours", color="white")
    ax3.set_ylabel("Final Marks", color="white")
    ax3.set_title("Study Hours vs Student Performance", color="white")
    ax3.tick_params(colors="white")

    for spine in ax3.spines.values():
        spine.set_color("#777777")

    st.pyplot(fig3)
    plt.close(fig3)

    # DATASET TABLE
    st.subheader("📋 Student Dataset")

    st.dataframe(data, width="stretch")

    # DOWNLOAD CSV
    csv_data = data.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Student Dataset",
        data=csv_data,
        file_name="student_performance_data.csv",
        mime="text/csv"
    )

else:
    st.warning("Please generate the student dataset first.")
