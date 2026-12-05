
from PIL import Image, ImageDraw
import os
import json

os.makedirs("dataset/traffic", exist_ok=True)
os.makedirs("metadata", exist_ok=True)

scenes = [
    {"name": "traffic_1", "light": "Red", "cars": 2, "pedestrians": 1},
    {"name": "traffic_2", "light": "Green", "cars": 3, "pedestrians": 2},
    {"name": "traffic_3", "light": "Yellow", "cars": 1, "pedestrians": 3},
    {"name": "traffic_4", "light": "Red", "cars": 4, "pedestrians": 2},
    {"name": "traffic_5", "light": "Green", "cars": 2, "pedestrians": 3},
    {"name": "traffic_6", "light": "Yellow", "cars": 3, "pedestrians": 1},
    {"name": "traffic_7", "light": "Red", "cars": 1, "pedestrians": 2},
    {"name": "traffic_8", "light": "Green", "cars": 4, "pedestrians": 1},
    {"name": "traffic_9", "light": "Yellow", "cars": 2, "pedestrians": 2},
    {"name": "traffic_10", "light": "Red", "cars": 3, "pedestrians": 3}
]

for scene in scenes:
    img = Image.new("RGB", (600, 400), "#87ceeb")
    draw = ImageDraw.Draw(img)

    # Road
    draw.rectangle((0, 220, 600, 400), fill="#555555")
    draw.line((0, 310, 600, 310), fill="white", width=4)

    # Traffic signal
    draw.rectangle((40, 40, 120, 190), fill="black")
    signal_colors = ["#555555"] * 3

    if scene["light"] == "Red":
        signal_colors[0] = "red"
    elif scene["light"] == "Yellow":
        signal_colors[1] = "yellow"
    else:
        signal_colors[2] = "green"

    draw.ellipse((55, 50, 105, 95), fill=signal_colors[0])
    draw.ellipse((55, 100, 105, 145), fill=signal_colors[1])
    draw.ellipse((55, 150, 105, 185), fill=signal_colors[2])

    # Cars
    for i in range(scene["cars"]):
        x = 180 + i * 100
        draw.rectangle((x, 245, x + 65, 285), fill="#1e90ff")
        draw.ellipse((x + 8, 275, x + 25, 295), fill="black")
        draw.ellipse((x + 42, 275, x + 59, 295), fill="black")

    # Pedestrians
    for i in range(scene["pedestrians"]):
        x = 180 + i * 100
        draw.ellipse((x, 100, x + 25, 125), fill="#ffcc99")
        draw.line((x + 12, 125, x + 12, 175), fill="black", width=5)
        draw.line((x + 12, 140, x - 5, 160), fill="black", width=4)
        draw.line((x + 12, 140, x + 30, 160), fill="black", width=4)

    img.save(f"dataset/traffic/{scene['name']}.png")

with open("metadata/traffic_metadata.json", "w") as file:
    json.dump(scenes, file, indent=4)

print("Successfully generated 10 traffic scenes!")
