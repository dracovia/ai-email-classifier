import streamlit as st
from email_classifier import classify_email, generate_reply
import csv
from datetime import datetime
import pandas as pd
import os
st.title("AI Email Classifier + Auto Reply Draft")

email_text = st.text_area("Paste the email/message here:")

if st.button("Analyze"):
    if email_text.strip() == "":
        st.warning("Please paste an email/message first.")
    else:
        category, priority, confidence, detected_keywords = classify_email(email_text)
        reply = generate_reply(category)
        with open("analysis_history.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                datetime.now(),
                email_text,
                category,
                priority,
                confidence,
                detected_keywords,
                reply
            ])
        st.success("Analysis saved to analysis_history.csv")
        st.subheader("Analysis Result")
        st.write("Category:", category)
        st.write("Priority:", priority)
        st.write("Confidence:", confidence)
        st.write("Detected Keywords:", detected_keywords)

        st.subheader("Suggested Reply")
        st.write(reply)

st.subheader("Analysis History")

try:
    df = pd.read_csv("analysis_history.csv", header=None)
    df.columns = [
        "Date",
        "Email",
        "Category",
        "Priority",
        "Confidence",
        "Detected Keywords",
        "Suggested Reply"
    ]
    selected_category = st.selectbox(
        "Filter by category:",
        ["All"] + list(df["Category"].unique())
    )

    selected_priority = st.selectbox(
        "Filter by priority:",
        ["All"] + list(df["Priority"].unique())
    )

    filtered_df = df

    if selected_category != "All":
        filtered_df = filtered_df[filtered_df["Category"] == selected_category]

    if selected_priority != "All":
        filtered_df = filtered_df[filtered_df["Priority"] == selected_priority]


    st.dataframe(filtered_df)
    st.subheader("Charts")

    category_counts = df["Category"].value_counts()
    st.bar_chart(category_counts)

    priority_counts = df["Priority"].value_counts()
    st.bar_chart(priority_counts)
    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Analysis History",
        data=csv_data,
        file_name="analysis_history.csv",
        mime="text/csv"
    )
    if st.button("Clear History"):
        if os.path.exists("analysis_history.csv"):
            os.remove("analysis_history.csv")
            st.success("Analysis history cleared.")
            st.rerun()
    else:
        st.info("No history file found.")
except FileNotFoundError:
    st.info("No analysis history yet.")