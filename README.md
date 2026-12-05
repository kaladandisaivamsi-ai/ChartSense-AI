ChartSense AI – Multi-Domain Visual Intelligence Testing Platform

1. Project Overview

ChartSense AI is an AI-powered visual intelligence testing platform that uses Google's Gemini Vision API to analyze images and answer questions about their visual content.

The platform evaluates AI-generated answers against verified answers and displays the testing performance through accuracy reports and answer history.

2. Problem Statement

Visual AI systems may sometimes produce incorrect answers when analyzing images. This project provides a testing platform to evaluate the accuracy of AI-generated responses across multiple visual domains.

3. Objectives

- Analyze images using Gemini AI.
- Test AI performance across multiple domains.
- Compare AI-generated answers with verified answers.
- Calculate correct and incorrect responses.
- Display overall and domain-wise accuracy.
- Maintain answer history.
- Download evaluation results in CSV format.

4. Project Domains

The platform supports three domains:

A. Charts

Analyzes chart images and answers questions about the information presented in them.

B. Indoor Scenes

Analyzes indoor environment images and identifies visible objects and surroundings.

C. Traffic Scenes

Analyzes traffic-related images and answers questions about vehicles and road scenes.

5. Technologies Used

- Python
- Streamlit
- Google Gemini Vision API
- Pandas
- Python-dotenv
- JSON

6. System Workflow

1. User opens the ChartSense AI application.
2. User selects a visual domain.
3. User selects an image from the dataset.
4. User enters a question about the image.
5. Gemini AI analyzes the image and generates an answer.
6. The generated answer is compared with the verified answer.
7. The platform calculates accuracy and displays the evaluation report.
8. Results can be downloaded as a CSV file.

7. Key Features

- Three visual intelligence domains.
- AI-powered image analysis.
- Automated answer evaluation.
- Correct and incorrect answer tracking.
- Overall accuracy calculation.
- Domain-wise accuracy reports.
- Answer history.
- CSV result download.

8. Project Structure

ChartSense-AI/
│
├── app.py
├── app_backup.py
├── requirements.txt
├── .gitignore
│
├── dataset/
│   ├── charts/
│   ├── indoor/
│   └── traffic/
│
└── metadata/
    ├── chart_metadata.json
    ├── indoor_metadata.json
    └── traffic_metadata.json

9. Installation and Execution

Step 1: Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Open the project folder

cd ChartSense-AI

Step 3: Install dependencies

pip install -r requirements.txt

Step 4: Configure the Gemini API key

Create a ".env" file in the project folder:

GEMINI_API_KEY=your_api_key_here

Never upload your actual API key to GitHub.

Step 5: Run the application

streamlit run app.py

10. Deployment

The application is deployed using Streamlit Community Cloud and uses GitHub as its source-code repository.

The Gemini API key is configured securely through Streamlit Cloud Secrets.

11. Expected Output

The application displays:

- Gemini AI-generated answers.
- Verified answer comparison.
- Correct and incorrect answer counts.
- Overall accuracy.
- Domain-wise accuracy.
- Answer history.
- Downloadable CSV evaluation reports.

12. Future Scope

- Support additional visual domains.
- Expand the image dataset.
- Improve evaluation methods.
- Add more detailed performance analytics.
- Support additional AI vision models.

13. Conclusion

ChartSense AI provides a platform for testing and evaluating AI-powered visual understanding across charts, indoor scenes, and traffic scenes. It combines image analysis, answer verification, performance evaluation, and downloadable reports in one application.

14. Live Application

Live Demo: https://chartsense-ai-gtyrjptrl7czkakiee97wl.streamlit.app

GitHub Repository: https://github.com/kaladandisaivamsi-ai/ChartSense-AI

---

Project Name: ChartSense AI
Project Type: AI-Based Visual Intelligence Testing Platform
Framework: Streamlit
AI Model: Google Gemini
