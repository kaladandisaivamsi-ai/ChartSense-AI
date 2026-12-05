
import os
import json
import string
from pathlib import Path

import streamlit as st
import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import types
os.chdir(Path(__file__).resolve().parent)

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")


# Page settings
st.set_page_config(
    page_title="ChartSense AI",
    page_icon="📊",
    layout="wide"
)

st.title("ChartSense AI")
st.subheader("Multi-Domain Visual Intelligence Testing Platform")

st.write(
    "Evaluate Gemini's visual understanding using charts, "
    "indoor scenes and traffic scenes."
)


# Normalize answers
def normalize(value):
    value = str(value).lower().strip()

    value = value.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = value.split()

    weekday_aliases = {
        "mon": "monday",
        "tue": "tuesday",
        "tues": "tuesday",
        "wed": "wednesday",
        "thu": "thursday",
        "thur": "thursday",
        "thurs": "thursday",
        "fri": "friday",
        "sat": "saturday",
        "sun": "sunday"
    }

    words = [
        weekday_aliases.get(word, word)
        for word in words
    ]

    return " ".join(words)


# Compare indoor object answers
def extract_objects(value):
    return sorted(
        normalize(item)
        for item in value.split(",")
        if normalize(item)
    )


# Store evaluation results
if "gemini_results" not in st.session_state:
    st.session_state.gemini_results = []


# Domain settings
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


# Sidebar
st.sidebar.title("Choose Domain")

domain = st.sidebar.selectbox(
    "Select a domain",
    ["Charts", "Indoor Scenes", "Traffic Scenes"]
)


# Load metadata
try:
    with open(metadata_files[domain], "r") as file:
        data = json.load(file)

except Exception as error:
    st.error(f"Could not load metadata: {error}")
    st.stop()


if not data:
    st.warning("No images available in this domain.")
    st.stop()


st.header(domain)


# Select image
selected = st.selectbox(
    "Select an image",
    data,
    format_func=lambda item: item["name"]
)


image_path = Path(image_folders[domain]) / (
    selected["name"] + ".png"
)


# Display image
if image_path.exists():
    st.image(str(image_path), width=500)
else:
    st.error("Image file not found!")
    st.stop()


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

st.info(
    "Gemini will analyse the selected image and generate "
    "its own answer."
)


# Ask Gemini
if st.button("Ask Gemini & Evaluate", type="primary"):

    if not api_key:
        st.error("API key not found. Check your .env file.")

    else:
        try:
            client = genai.Client(api_key=api_key)

            image_data = image_path.read_bytes()

            image_part = types.Part.from_bytes(
                data=image_data,
                mime_type="image/png"
            )

            prompt = f"""
            Carefully analyse the image.

            Question: {question}

            Answer using only the information visible in the image.

            Give only the answer, without an explanation.

            If the question asks for multiple objects,
            return the object names separated by commas.
            """

            with st.spinner("Gemini is analysing the image..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=[prompt, image_part]
                )

            client.close()

            gemini_answer = (
                response.text.strip()
                if response.text
                else ""
            )

            if not gemini_answer:
                st.error("Gemini returned an empty answer.")

            else:

                # Compare answers
                if domain == "Indoor Scenes":

                    is_correct = (
                        extract_objects(gemini_answer)
                        == extract_objects(answer)
                    )

                else:

                    is_correct = (
                        normalize(gemini_answer)
                        == normalize(answer)
                    )


                # Store result
                result = (
                    "Correct" if is_correct else "Incorrect"
                )

                st.session_state.gemini_results.append({
                    "Domain": domain,
                    "Image": selected["name"],
                    "Question": question,
                    "Gemini Answer": gemini_answer,
                    "Verified Answer": answer,
                    "Result": result
                })


                # Display answer
                st.subheader("Gemini's Answer")
                st.write(gemini_answer)

                st.write("Verified answer:", answer)

                if is_correct:
                    st.success("Gemini answered correctly!")
                else:
                    st.error("Gemini's answer does not match.")


        except Exception as error:
            st.error("Gemini evaluation failed.")
            st.write(type(error).__name__)
            st.write(str(error))


# Evaluation report
st.divider()
st.header("Gemini Evaluation Report")


if st.session_state.gemini_results:

    results_df = pd.DataFrame(
        st.session_state.gemini_results
    )

    total = len(results_df)

    correct = (
        results_df["Result"] == "Correct"
    ).sum()

    incorrect = total - correct

    accuracy = (correct / total) * 100


    # Overall metrics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Attempts", total)
    col2.metric("Correct Answers", correct)
    col3.metric("Incorrect Answers", incorrect)
    col4.metric("Accuracy", f"{accuracy:.2f}%")


    # Domain-wise accuracy
    st.subheader("Domain-wise Accuracy")

    domain_stats = (
        results_df.groupby("Domain")
        .agg(
            Total_Attempts=("Result", "count"),
            Correct_Answers=(
                "Result",
                lambda x: (x == "Correct").sum()
            )
        )
        .reset_index()
    )

    domain_stats["Accuracy (%)"] = (
        domain_stats["Correct_Answers"]
        / domain_stats["Total_Attempts"] * 100
    )

    st.dataframe(
        domain_stats,
        use_container_width=True
    )


    # Performance chart
    st.subheader("Domain Performance Comparison")

    chart_data = domain_stats.set_index("Domain")[
        ["Accuracy (%)"]
    ]

    st.bar_chart(chart_data)


    # Answer history
    st.subheader("Gemini Answer History")

    st.dataframe(
        results_df,
        use_container_width=True
    )


    # Download report
    csv_data = results_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "Download Gemini Evaluation Report",
        data=csv_data,
        file_name="chartsense_gemini_report.csv",
        mime="text/csv"
    )


else:
    st.info(
        "Select an image and click Ask Gemini & Evaluate "
        "to generate the AI evaluation report."
    )


st.divider()

st.caption(
    "ChartSense AI | Multi-Domain Visual Intelligence Testing Platform"
)
