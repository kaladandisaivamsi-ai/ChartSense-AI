
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found. Check your .env file.")

else:
    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents="Reply with: ChartSense AI connection successful."
        )

        print("Gemini connection successful!")
        print("Gemini response:", response.text)

        client.close()

    except Exception as error:
        print("Connection failed.")
        print("Error type:", type(error).__name__)
        print("Full error:", str(error))
