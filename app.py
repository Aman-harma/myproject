from flask import Flask, request, jsonify, send_from_directory
from pymongo import MongoClient

app = Flask(__name__)

client = MongoClient("mongodb://admin:password@mongo:27017/")
db = client.testdb

# Serve frontend
@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/add", methods=["POST"])
def add():
    data = request.json
    db.users.insert_one(data)
    return {"message": "User added"}

@app.route("/users")
def users():
    data = list(db.users.find({}, {"_id": 0}))
    return jsonify({"users": data})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)