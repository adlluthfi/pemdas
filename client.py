import requests

url = "http://127.0.0.1:5000/sensor"

id_kelembapan = int(input("Masukkan ID: "))
nilai = float(input("Masukkan kelembapan: "))

payload = {
    "id": id_kelembapan,
    "data": nilai
}

response = requests.post(url, json=payload)

print("Status Code:", response.status_code)
print("Response:", response.json())