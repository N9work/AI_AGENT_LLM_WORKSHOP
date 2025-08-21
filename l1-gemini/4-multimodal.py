import os
from google import genai
from PIL import Image

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

image = Image.open("bird.jpg")
image.thumbnail([512,512])
image1 = Image.open("snake.jpg")
image1.thumbnail([512,512])

response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=[
        image,
        image1,
        "Which is the most deadliest animal?"
    ]
)
print("\nResponse:")
print(response.text)