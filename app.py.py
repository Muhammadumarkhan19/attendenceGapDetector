import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

THRESHOLD = 75

st.set_page_config(page_title="Attendance Dashboard", layout="wide")

st.title("📊 Attendance Gap Detector Dashboard")

uploaded_file = st.file_uploader("Upload Attendance CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # ---------------- Calculation ----------------
    df["Percentage"] = (df["AttendedClasses"] / df["TotalClasses"]) * 100
    df["Deficit"] = ((THRESHOLD / 100) * df["TotalClasses"]) - df["AttendedClasses"]
    df["Deficit"] = df["Deficit"].apply(lambda x: max(0, int(x)))

    low_df = df[df["Percentage"] < THRESHOLD]

    # ---------------- Layout ----------------
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📋 All Students")
        st.dataframe(df)

    with col2:
        st.subheader("⚠️ Low Attendance")
        st.dataframe(low_df)

    # ---------------- GRAPH 1: Attendance Bar Chart ----------------
    st.subheader("📊 Attendance Percentage Chart")

    fig, ax = plt.subplots()
    ax.bar(df["Name"], df["Percentage"])
    ax.axhline(y=THRESHOLD, color="r", linestyle="--", label="Threshold 75%")

    plt.xticks(rotation=45, ha="right")
    ax.set_ylabel("Attendance %")
    ax.set_title("Student Attendance Overview")
    ax.legend()

    st.pyplot(fig)

    # ---------------- GRAPH 2: Pie Chart ----------------
    st.subheader("🥧 Attendance Distribution")

    labels = ["Above 75%", "Below 75%"]
    sizes = [len(df[df["Percentage"] >= THRESHOLD]),
             len(df[df["Percentage"] < THRESHOLD])]

    fig2, ax2 = plt.subplots()
    ax2.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=90)

    st.pyplot(fig2)

    # ---------------- Warnings ----------------
    st.subheader("🔔 Warning Messages")

    for _, row in low_df.iterrows():
        st.warning(
            f"{row['Name']} → {row['Percentage']:.1f}% attendance (Below threshold)"
        )

    # ---------------- Download ----------------
    st.download_button(
        "⬇ Download Report CSV",
        df.to_csv(index=False),
        "attendance_report.csv",
        "text/csv"
    )

else:
    st.info("Upload a CSV file to visualize attendance data.")