import os
import sys
from transformers import pipeline
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

qa = sys.argv[1]

client = OpenAI (
    
    base_url = "https://router.huggingface.co/v1",
    api_key=os.getenv("HF_API_KEY"),
)

messages = [
    {
    "role" : "system",
    "content" : "Sen text to text mantığıyla çalışan, sorulara cevap verebilen, gerative bir yapay zeka asistanısın",
    },
    {
    "role" : "user",
    "content" : qa,
    }
]

try:
    answer = client.chat.completions.create(model="Qwen/Qwen2.5-7B-Instruct", messages=messages, temperature=0.7, max_tokens=200)
    print(answer.choices[0].message.content)
except Exception as e:
    print(f"\n Error: {e}")




