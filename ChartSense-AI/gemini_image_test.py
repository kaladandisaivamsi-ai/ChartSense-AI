
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found. Check your .env file.")

else:
    try:
        # Connect to Gemini
        client = genai.Client(api_key=api_key)

        # Find the first chart image
        image_path = next(
            Path("dataset/charts").glob("*.png"),
            None
        )

        if image_path is None:
            print("No chart images found!")
        else:
            # Read image
            image_data = image_path.read_bytes()

            # Send image and question to Gemini
            image_part = types.Part.from_bytes(
                data=image_data,
                mime_type="image/png"
            )

            question = """
            Look at this chart carefully.
            Describe what the chart shows.
            Give a short answer.
            """

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=[question, image_part]
            )

            print("Gemini image analysis successful!")
            print("Image:", image_path.name)
            print("Gemini answer:")
            print(response.text)

        client.close()

    except Exception as error:
        print("Connection failed.")
        print("Error type:", type(error).__name__)
        print("Full error:", str(error))
