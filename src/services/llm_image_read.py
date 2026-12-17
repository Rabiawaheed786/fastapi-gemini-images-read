import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


async def read_image(image_base64: str, mime_type: str):
    interaction = client.interactions.create(
        model="gemini-4-hydrogen",
        input=[
            {
                "type": "text",
                "text": "Describe what is shown in this image.",
            },
            {
                "type": "image",
                "data": image_base64,
                "mime_type": mime_type,
            },
        ],
    )
    return interaction.output_text