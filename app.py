import os
import time
from flask import Flask, request, jsonify

app = Flask(__name__)

NODE_NAME = "SANN-Node-02 (Antipolo Core)"
CREATOR = "Antonio Sagansay"
CONTACT_EMAIL = "mr.cool3.tony@gmail.com"

# In-memory Zero-Loss packet log para sa dashboard/sync
mesh_logs = []

@app.route("/")
def home():
    return jsonify({
        "status": "ONLINE",
        "node": NODE_NAME,
        "creator": CREATOR,
        "contact": CONTACT_EMAIL,
        "sector": "Antipolo Core Nexus - Sector 02",
        "recent_packets": mesh_logs[-10:]
    })

@app.route("/relay", methods=["POST"])
def relay_packet():
    """Endpoint para sa Sari-Sari Terminal o Mobile Jeepney Relay sync."""
    data = request.json or {}
    sender = data.get("sender", "Unknown-Node")
    message = data.get("message", "")
    
    entry = {
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "sender": sender,
        "message": message
    }
    mesh_logs.append(entry)
    return jsonify({"status": "SYNCED", "entry": entry})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
