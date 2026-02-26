import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
load_dotenv()
client = InferenceClient(
    api_key=os.getenv("HF_API_KEY_"),
)
image =client.text_to_image(
    "A futuristic city scene with sky screpers,futuristic cars, people wearing futuristik fasion clothing, neon red, blue lights",
    model="Tongyi-MAI/Z-Image-Turbo",
)
image.save("future.png")