import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="AI Student Performance Predictor",
    page_icon="🎓",
    layout="wide"
)

# Database
conn = sqlite3.connect("student.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    study_hours REAL,
    attendance REAL,
    previous_score REAL,
    predicted_score REAL
)
""")

conn.commit()

# Sidebar
st.sidebar.title("🎓 Student Analytics")

page = st.sidebar.radio(
    "Navigation",
    ["Prediction", "History", "Analytics"]
)

# Prediction Page
if page == "Prediction":

    st.title("🎓 AI Student Performance Predictor")

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        study_hours = st.number_input(
            "Study Hours",
            min_value=0.0,
            max_value=24.0,
            value=5.0
        )

    with col2:
        attendance = st.number_input(
            "Attendance (%)",
            min_value=0.0,
            max_value=100.0,
            value=75.0
        )

    with col3:
        previous_score = st.number_input(
            "Previous Score",
            min_value=0.0,
            max_value=100.0,
            value=60.0
        )

    if st.button("Predict Performance"):

        predicted_score = (
            (study_hours * 5)
            + (attendance * 0.3)
            + (previous_score * 0.5)
        )

        predicted_score = min(predicted_score, 100)

        cursor.execute(
            """
            INSERT INTO predictions
            (study_hours, attendance, previous_score, predicted_score)
            VALUES (?, ?, ?, ?)
            """,
            (
                study_hours,
                attendance,
                previous_score,
                predicted_score
            )
        )

        conn.commit()

        st.metric(
            "Predicted Score",
            f"{predicted_score:.2f}"
        )

        if predicted_score >= 85:
            st.success("🟢 Low Risk Student")
        elif predicted_score >= 60:
            st.warning("🟡 Medium Risk Student")
        else:
            st.error("🔴 High Risk Student")

# History Page
elif page == "History":

    st.title("📊 Prediction History")

    history = pd.read_sql_query(
        "SELECT * FROM predictions ORDER BY id DESC",
        conn
    )

    st.dataframe(
        history,
        use_container_width=True
    )

    csv = history.to_csv(index=False)

    st.download_button(
        "📥 Download History CSV",
        csv,
        "prediction_history.csv",
        "text/csv"
    )

# Analytics Page
elif page == "Analytics":

    st.title("📈 Analytics Dashboard")

    history = pd.read_sql_query(
        "SELECT * FROM predictions",
        conn
    )

    if history.empty:
        st.warning("No prediction data available.")
    else:

        avg_score = history["predicted_score"].mean()

        st.metric(
            "Average Predicted Score",
            f"{avg_score:.2f}"
        )

        st.subheader("Prediction Trend")

        fig, ax = plt.subplots()

        ax.plot(
            history["id"],
            history["predicted_score"],
            marker="o"
        )

        ax.set_xlabel("Prediction ID")
        ax.set_ylabel("Predicted Score")

        st.pyplot(fig)

        st.subheader("Risk Distribution")

        low = len(
            history[
                history["predicted_score"] >= 85
            ]
        )

        medium = len(
            history[
                (history["predicted_score"] >= 60)
                & (history["predicted_score"] < 85)
            ]
        )

        high = len(
            history[
                history["predicted_score"] < 60
            ]
        )

        fig2, ax2 = plt.subplots()

        ax2.pie(
            [low, medium, high],
            labels=[
                "Low Risk",
                "Medium Risk",
                "High Risk"
            ],
            autopct="%1.1f%%"
        )

        st.pyplot(fig2)