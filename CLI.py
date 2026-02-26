import requests
import json

def main():
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    if response.status_code == 200:
        
        print("İstek başarılı!")
        data = response.json()
        print(json.dumps(data, indent=2))
        with open("output.json", "w",encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
    else:
        print(f"İstek başarısız oldu. Hata kodu: {response.status_code}")

main()