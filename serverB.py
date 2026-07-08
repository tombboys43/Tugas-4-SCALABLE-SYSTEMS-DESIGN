from flask import Flask, request, jsonify

app = Flask(__name__)

database={
    "saldo":1000
}

@app.route("/read")
def read():
    return jsonify(database)

@app.route("/update",methods=["POST"])
def update():

    global database

    data=request.json

    database["saldo"]=data["saldo"]

    return jsonify({"status":"ok"})

app.run(port=5001)