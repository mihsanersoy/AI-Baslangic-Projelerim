import requests
import json

def Open_Meteo():
    url = requests.get("https://api.open-meteo.com/v1/forecast?latitude=41.01&longitude=28.97&current_weather=true")
    if url.status_code == 200:
        print("bağlantı başarılı")
        data = url.json()
        print(json.dumps(data, indent=4))
        with open("Hava_durumu.json", "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

Open_Meteo()
