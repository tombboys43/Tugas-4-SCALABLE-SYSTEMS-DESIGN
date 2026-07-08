from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

database = {
    "saldo":1000
}

@app.route("/read")
def read():
    return jsonify(database)

@app.route("/write", methods=["POST"])
def write():

    global database

    data = request.json

    database["saldo"] = data["saldo"]

    # kirim ke node lain
    try:
        requests.post("http://localhost:5001/update",json=data,timeout=1)
    except:
        print("Node B gagal")

    try:
        requests.post("http://localhost:5002/update",json=data,timeout=1)
    except:
        print("Node C gagal")

    return jsonify({
        "status":"berhasil",
        "data":database
    })

@app.route("/update", methods=["POST"])
def update():

    global database

    data=request.json

    database["saldo"]=data["saldo"]

    return jsonify({"status":"sinkron"})

app.run(port=5000)