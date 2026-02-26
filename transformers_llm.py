import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_API_KEY"),
)


message_log = [
    {"role" : "system",
    "content" : "Çok yönlü generative bir yapay zekasın. Kullanıcı isteklerini anlayabilir ve cevap üretebilrisin.",
    }
]
print("AI is active. print \"exit\" for exit")


while True:
    user_input=input("\nUser ")
    if user_input.lower() == "exit":
        break
    message_log.append({"role": "user", "content":user_input})

    completion = client.chat.completions.create(
        model="Qwen/Qwen2.5-7B-Instruct",
        messages=message_log
)
    AI_answer = completion.choices[0].message.content

    print(f"\nAI: {AI_answer}")

    message_log.append({"role": "assistant", "content" : AI_answer })
