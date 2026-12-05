
import streamlit as st
import os
import json
import pandas as pd

st.set_page_config(
    page_title="ChartSense AI",
    page_icon="📊",
    layout="wide"
)

if "results" not in st.session_state:
    st.session_state.results = []

st.title("ChartSense AI")
st.subheader("Multi-Domain Visual Intelligence Testing Platform")

st.write(
    "Test visual understanding using charts, indoor scenes "
    "and traffic scenes."
)

st.sidebar.title("Choose Domain")

domain = st.sidebar.selectbox(
    "Select a domain",
    ["Charts", "Indoor Scenes", "Traffic Scenes"]
)

metadata_files = {
    "Charts": "metadata/chart_metadata.json",
    "Indoor Scenes": "metadata/indoor_metadata.json",
    "Traffic Scenes": "metadata/traffic_metadata.json"
}

image_folders = {
    "Charts": "dataset/charts",
    "Indoor Scenes": "dataset/indoor",
    "Traffic Scenes": "dataset/traffic"
}

# Load metadata
with open(metadata_files[domain], "r") as file:
    data = json.load(file)

st.header(domain)

# Select an image
selected = st.selectbox(
    "Select an image",
    data,
    format_func=lambda item: item["name"]
)

image_path = os.path.join(
    image_folders[domain],
    selected["name"] + ".png"
)

# Display image
if os.path.exists(image_path):
    st.image(image_path, width=500)
else:
    st.error("Image file not found!")

# Prepare question and verified answer
if domain == "Charts":
    question = selected["question"]
    answer = str(selected["answer"])

elif domain == "Indoor Scenes":
    question = "Which objects are visible in this room?"
    answer = ", ".join(selected["objects"])

else:
    question = "What is the traffic light color?"
    answer = selected["light"]

st.subheader("Question")
st.write(question)

user_answer = st.text_input("Enter your answer")

# Check answer
if st.button("Check Answer"):

    if not user_answer.strip():
        st.warning("Please enter your answer.")

    else:
        if domain == "Indoor Scenes":
            user_objects = sorted(
                x.strip().lower()
                for x in user_answer.split(",")
                if x.strip()
            )

            correct_objects = sorted(
                x.strip().lower()
                for x in answer.split(",")
                if x.strip()
            )

            is_correct = user_objects == correct_objects

        else:
            is_correct = (
                user_answer.strip().lower() == answer.strip().lower()
            )

        if is_correct:
            st.success("Correct answer!")
            result = "Correct"
        else:
            st.error("Incorrect answer!")
            result = "Incorrect"

        st.write("Verified answer:", answer)

        st.session_state.results.append({
            "Domain": domain,
            "Image": selected["name"],
            "Question": question,
            "User Answer": user_answer,
            "Correct Answer": answer,
            "Result": result
        })

# Evaluation report
st.divider()
st.header("Evaluation Report")

if st.session_state.results:

    results_df = pd.DataFrame(st.session_state.results)

    total = len(results_df)
    correct = (results_df["Result"] == "Correct").sum()
    incorrect = total - correct
    accuracy = (correct / total) * 100

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Attempts", total)
    col2.metric("Correct Answers", correct)
    col3.metric("Incorrect Answers", incorrect)
    col4.metric("Accuracy", f"{accuracy:.2f}%")

    st.subheader("Answer History")
    st.dataframe(results_df, use_container_width=True)

    csv_data = results_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Evaluation Report",
        data=csv_data,
        file_name="chartsense_evaluation.csv",
        mime="text/csv"
    )

else:
    st.info("Answer questions to generate your evaluation report.")

st.divider()
st.caption("ChartSense AI | Visual Task Factory")
