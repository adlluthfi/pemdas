import requests

url = "http://127.0.0.1:5000/users"

id_user = int(input("Masukkan ID: "))
nama = input("Masukkan nama: ")

data = {
    "id": id_user,
    "nama": nama
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())