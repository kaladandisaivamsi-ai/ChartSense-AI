
from PIL import Image, ImageDraw
import os
import json

os.makedirs("dataset/indoor", exist_ok=True)
os.makedirs("metadata", exist_ok=True)

scenes = [
    {"name": "bedroom_1", "objects": ["Bed", "Lamp", "Window"]},
    {"name": "bedroom_2", "objects": ["Bed", "Table", "Chair"]},
    {"name": "bedroom_3", "objects": ["Bed", "Cupboard", "Lamp"]},
    {"name": "kitchen_1", "objects": ["Refrigerator", "Table", "Chair"]},
    {"name": "kitchen_2", "objects": ["Stove", "Sink", "Refrigerator"]},
    {"name": "kitchen_3", "objects": ["Table", "Chair", "Window"]},
    {"name": "livingroom_1", "objects": ["Sofa", "TV", "Table"]},
    {"name": "livingroom_2", "objects": ["Sofa", "Lamp", "Window"]},
    {"name": "livingroom_3", "objects": ["TV", "Chair", "Table"]},
    {"name": "livingroom_4", "objects": ["Sofa", "TV", "Lamp"]}
]

for scene in scenes:
    img = Image.new("RGB", (600, 400), "#eeeeee")
    draw = ImageDraw.Draw(img)

    # Room floor and wall
    draw.rectangle((0, 0, 600, 280), fill="#f5e6ca")
    draw.rectangle((0, 280, 600, 400), fill="#c49a6c")

    # Window
    draw.rectangle((430, 40, 550, 160), fill="#87ceeb")
    draw.line((490, 40, 490, 160), fill="white", width=5)
    draw.line((430, 100, 550, 100), fill="white", width=5)

    # Draw objects
    positions = {
        "Bed": (40, 190, 250, 320),
        "Window": (430, 40, 550, 160),
        "Lamp": (300, 100, 350, 190),
        "Table": (250, 270, 380, 330),
        "Chair": (400, 230, 490, 350),
        "Cupboard": (40, 50, 160, 230),
        "Refrigerator": (40, 60, 150, 250),
        "Stove": (200, 220, 350, 300),
        "Sink": (380, 220, 520, 290),
        "Sofa": (40, 230, 280, 340),
        "TV": (350, 100, 520, 220)
    }

    colors = {
        "Bed": "#4169e1",
        "Window": "#87ceeb",
        "Lamp": "#ffd700",
        "Table": "#8b4513",
        "Chair": "#cd853f",
        "Cupboard": "#654321",
        "Refrigerator": "#c0c0c0",
        "Stove": "#555555",
        "Sink": "#4682b4",
        "Sofa": "#228b22",
        "TV": "#222222"
    }

    for obj in scene["objects"]:
        x1, y1, x2, y2 = positions[obj]
        draw.rectangle(
            (x1, y1, x2, y2),
            fill=colors[obj],
            outline="black",
            width=3
        )
        draw.text((x1 + 5, y1 + 5), obj, fill="white")

    img.save(f"dataset/indoor/{scene['name']}.png")

# Save scene information
with open("metadata/indoor_metadata.json", "w") as file:
    json.dump(scenes, file, indent=4)

print("Successfully generated 10 indoor scenes!")
