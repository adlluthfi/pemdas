from flask import Flask, request, jsonify

app = Flask(__name__)

users = [
    {"id": 1, "nama": "Andi"},
    {"id": 2, "nama": "Budi"},
    {"id": 3, "nama": "Citra"}
]


# GET - Mengambil seluruh data
@app.get("/users")
def get_users():
    return jsonify(users)


# POST - Menambahkan data
@app.post("/users")
def add_user():
    data = request.get_json()

    users.append(data)

    return jsonify(data), 201


# DELETE - Menghapus data
@app.delete("/users/<int:id>")
def delete_user(id):
    for user in users:
        if user["id"] == id:
            users.remove(user)
            return jsonify({"message": "User berhasil dihapus"})

    return jsonify({"message": "User tidak ditemukan"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0",debug=True)