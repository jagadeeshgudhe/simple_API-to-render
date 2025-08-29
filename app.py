from flask import Flask, request, jsonify

app = Flask(__name__)
appointments = []

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/appointments", methods=["POST"])
def create_appointment():
    data = request.json
    appointments.append(data)
    return jsonify({"message": "Appointment created", "data": data}), 201

@app.route("/appointments", methods=["GET"])
def get_appointments():
    return jsonify(appointments), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
