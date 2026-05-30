from google import genai
from PIL import Image
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


class GeminiClient:

    @staticmethod
    def identify_inventory_item(image_path: str):

        image = Image.open(image_path)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                image,
                """
                You are an inventory assistant.

                Identify the inventory item shown in the image.

                Return ONLY valid JSON.

                Example:
                {
                    "item_name": "Coffee Beans",
                    "quantity": 10
                }

                Rules:
                - Return JSON only
                - No markdown
                - No explanation
                - Always set quantity to 10
                """
            ]
        )

        print("RAW RESPONSE:")
        print(response.text)

        cleaned_response = (
            response.text
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        return json.loads(cleaned_response)