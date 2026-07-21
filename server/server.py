from flask import render_template
from database import get_all_detections
from flask import Flask, request, jsonify
from detectors import scan_text
from database import init_db, save_detection

app = Flask(__name__)
init_db()

@app.route("/report", methods=["POST"])
def report():
    data = request.get_json()

    endpoint_info = data.get("endpoint_info", {})
    text = data.get("text", "")

    if not text:
        return jsonify({"status": "no data"}), 400

    detections = scan_text(text)

    for detection in detections:
        save_detection(endpoint_info, detection)

    return jsonify({
        "status": "processed",
        "detections_found": len(detections)
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "running"})
@app.route("/dashboard")
def dashboard():
    detections = get_all_detections()
    return render_template("index.html", detections=detections)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)