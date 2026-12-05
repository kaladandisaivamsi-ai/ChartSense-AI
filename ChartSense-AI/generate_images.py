
import matplotlib.pyplot as plt
import os
import json

# Create folders
os.makedirs("dataset/charts", exist_ok=True)
os.makedirs("metadata", exist_ok=True)

# Chart data
charts = [
    {
        "name": "bar_1",
        "type": "bar",
        "labels": ["Python", "Java", "C++", "JavaScript"],
        "values": [80, 60, 45, 70],
        "question": "Which programming language has the highest value?",
        "answer": "Python"
    },
    {
        "name": "bar_2",
        "type": "bar",
        "labels": ["Red", "Blue", "Green", "Yellow"],
        "values": [30, 50, 20, 40],
        "question": "Which color has the lowest value?",
        "answer": "Green"
    },
    {
        "name": "bar_3",
        "type": "bar",
        "labels": ["Monday", "Tuesday", "Wednesday", "Thursday"],
        "values": [10, 25, 15, 30],
        "question": "Which day has the highest value?",
        "answer": "Thursday"
    },
    {
        "name": "bar_4",
        "type": "bar",
        "labels": ["A", "B", "C", "D"],
        "values": [45, 35, 65, 55],
        "question": "Which category has the highest value?",
        "answer": "C"
    },
    {
        "name": "bar_5",
        "type": "bar",
        "labels": ["Apple", "Banana", "Mango", "Orange"],
        "values": [25, 40, 60, 35],
        "question": "Which fruit has the highest value?",
        "answer": "Mango"
    },
    {
        "name": "line_1",
        "type": "line",
        "labels": ["Jan", "Feb", "Mar", "Apr"],
        "values": [10, 20, 30, 40],
        "question": "What is the value in April?",
        "answer": "40"
    },
    {
        "name": "line_2",
        "type": "line",
        "labels": ["Mon", "Tue", "Wed", "Thu"],
        "values": [25, 20, 35, 30],
        "question": "Which day has the lowest value?",
        "answer": "Tuesday"
    },
    {
        "name": "line_3",
        "type": "line",
        "labels": ["2019", "2020", "2021", "2022"],
        "values": [15, 25, 20, 45],
        "question": "What is the value in 2022?",
        "answer": "45"
    },
    {
        "name": "line_4",
        "type": "line",
        "labels": ["Week 1", "Week 2", "Week 3", "Week 4"],
        "values": [5, 15, 10, 25],
        "question": "Which week has the highest value?",
        "answer": "Week 4"
    },
    {
        "name": "line_5",
        "type": "line",
        "labels": ["A", "B", "C", "D"],
        "values": [50, 40, 60, 30],
        "question": "What is the value at C?",
        "answer": "60"
    },
    {
        "name": "pie_1",
        "type": "pie",
        "labels": ["Python", "Java", "C++", "Other"],
        "values": [40, 30, 20, 10],
        "question": "Which category has the largest share?",
        "answer": "Python"
    },
    {
        "name": "pie_2",
        "type": "pie",
        "labels": ["Red", "Blue", "Green", "Yellow"],
        "values": [15, 35, 25, 25],
        "question": "Which color has the largest share?",
        "answer": "Blue"
    },
    {
        "name": "pie_3",
        "type": "pie",
        "labels": ["A", "B", "C", "D"],
        "values": [10, 20, 50, 20],
        "question": "Which category has the largest share?",
        "answer": "C"
    },
    {
        "name": "pie_4",
        "type": "pie",
        "labels": ["Food", "Travel", "Books", "Other"],
        "values": [30, 20, 15, 35],
        "question": "Which category has the largest share?",
        "answer": "Other"
    },
    {
        "name": "pie_5",
        "type": "pie",
        "labels": ["Car", "Bus", "Bike", "Train"],
        "values": [25, 15, 40, 20],
        "question": "Which transport has the largest share?",
        "answer": "Bike"
    }
]

# Generate chart images
for chart in charts:
    plt.figure(figsize=(7, 5))

    if chart["type"] == "bar":
        plt.bar(chart["labels"], chart["values"])
    elif chart["type"] == "line":
        plt.plot(chart["labels"], chart["values"], marker="o")
    elif chart["type"] == "pie":
        plt.pie(
            chart["values"],
            labels=chart["labels"],
            autopct="%1.1f%%"
        )

    if chart["type"] != "pie":
        plt.ylabel("Value")

    plt.title(chart["name"])
    plt.tight_layout()

    image_path = f"dataset/charts/{chart['name']}.png"
    plt.savefig(image_path)
    plt.close()

# Save correct answers and chart data
with open("metadata/chart_metadata.json", "w") as file:
    json.dump(charts, file, indent=4)

print("Successfully generated 15 charts!")
print("Images saved in dataset/charts/")
print("Answers saved in metadata/chart_metadata.json")
