import requests
import json

def main():
    url = requests.get("https://www.cheapshark.com/api/1.0/deals?storeID=1&upperPrice=15")
    if url.status_code == 200:
        print("bağlantı başarılıdır")
        data = url.json()
        print(json.dumps(data, indent = 4))
        with open("İndirim listesi.json", "w", encoding="utf-8") as file :
            json.dump(data, file, indent = 4, ensure_ascii=False)
            

    else:
        print("bağlantı başarısız")

main()