import os
import time
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# Commercial API Key (palitan mo ito sa Render Environment Variables kung gusto mong baguhin)
COMMERCIAL_API_KEY = os.environ.get("SANN_API_KEY", "SANN-ANTIPOLO-PRO-2026")

NODE_INFO = {
    "node": "SANN-Node-02 (Antipolo Core)",
    "sector": "Antipolo Core Nexus - Sector 02, Philippines",
    "creator": "Antonio Sagansay",
    "contact": "mr.cool3.tony@gmail.com",
    "license": "Proprietary Commercial License — All Rights Reserved",
    "architecture": "Zero-Loss Decentralized Edge Mesh (Sari-Sari Terminal + Jeepney Relay)"
}

mesh_logs = [
    {
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "sender": "Antipolo-Core-02 [SYSTEM]",
        "message": "SANN Node 02 Commercial Gateway initialized. API Key protection active."
    }
]

HTML_DASHBOARD = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SANN Node 02 | Antipolo Core Nexus</title>
    <style>
        body { background: #0b0f19; color: #e2e8f0; font-family: system-ui, sans-serif; margin: 0; padding: 24px; }
        .container { max-width: 800px; margin: 0 auto; }
        .card { background: #111827; border: 1px solid #1e293b; border-radius: 12px; padding: 20px; margin-bottom: 20px; }
        .badge { background: #065f46; color: #34d399; padding: 4px 10px; border-radius: 999px; font-size: 12px; font-weight: bold; }
        .lock-badge { background: #78350f; color: #fbbf24; padding: 4px 10px; border-radius: 999px; font-size: 12px; font-weight: bold; margin-left: 6px; }
        h1 { margin: 12px 0 6px; color: #38bdf8; font-size: 24px; }
        .meta { color: #94a3b8; font-size: 14px; line-height: 1.6; }
        .log-item { border-left: 3px solid #38bdf8; padding-left: 12px; margin: 12px 0; font-size: 14px; }
        .sender { color: #38bdf8; font-weight: bold; }
        .time { color: #64748b; font-size: 12px; }
        input, button { padding: 10px; border-radius: 6px; border: 1px solid #334155; background: #1e293b; color: #fff; }
        button { background: #0284c7; border: none; font-weight: bold; cursor: pointer; }
        button:hover { background: #0369a1; }
    </style>
</head>
<body>
    <div class="container">
        <div class="card">
            <span class="badge">● ONLINE — GLOBAL GATEWAY</span>
            <span class="lock-badge">🔒 COMMERCIAL API PROTECTED</span>
            <h1>{{ info.node }}</h1>
            <div class="meta">
                <strong>Creator & Architect:</strong> {{ info.creator }} ({{ info.contact }})<br>
                <strong>Sector:</strong> {{ info.sector }}<br>
                <strong>License:</strong> {{ info.license }}<br>
                <strong>Architecture:</strong> {{ info.architecture }}
            </div>
        </div>

        <div class="card">
            <h3 style="margin-top:0; color:#f8fafc;">Authorized Node Broadcast (API Key Required)</h3>
            <form onsubmit="sendPacket(event)" style="display:flex; gap:8px; flex-wrap:wrap;">
                <input id="apikey" type="password" placeholder="Commercial API Key" required style="flex:1;">
                <input id="sender" placeholder="Node ID (e.g. Jeepney-01)" required style="flex:1;">
                <input id="message" placeholder="Message payload..." required style="flex:2;">
                <button type="submit">Transmit</button>
            </form>
            <p style="font-size:12px; color:#94a3b8; margin-bottom:0;">
                Need an enterprise API key or commercial node license? Contact <strong>{{ info.contact }}</strong>.
            </p>
        </div>

        <div class="card">
            <h3 style="margin-top:0; color:#f8fafc;">Live Zero-Loss Mesh Feed</h3>
            {% for log in logs|reverse %}
            <div class="log-item">
                <div class="time">{{ log.timestamp }}</div>
                <div><span class="sender">[{{ log.sender }}]:</span> {{ log.message }}</div>
            </div>
            {% endfor %}
        </div>
    </div>
    <script>
        async function sendPacket(e) {
            e.preventDefault();
            const res = await fetch('/relay', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-API-KEY': document.getElementById('apikey').value
                },
                body: JSON.stringify({
                    sender: document.getElementById('sender').value,
                    message: document.getElementById('message').value
                })
            });
            if (res.status === 401) {
                alert('ACCESS DENIED: Invalid or missing Commercial API Key. Contact mr.cool3.tony@gmail.com to purchase a license.');
                return;
            }
            location.reload();
        }
    </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_DASHBOARD, info=NODE_INFO, logs=mesh_logs[-15:])

@app.route("/api/status")
def api_status():
    return jsonify({"status": "ONLINE", **NODE_INFO, "recent_packets": mesh_logs[-10:]})

@app.route("/relay", methods=["POST"])
def relay_packet():
    provided_key = request.headers.get("X-API-KEY", "")
    if provided_key != COMMERCIAL_API_KEY:
        return jsonify({
            "error": "Unauthorized — Commercial API Key required",
            "licensing_contact": "mr.cool3.tony@gmail.com"
        }), 401

    data = request.json or {}
    entry = {
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "sender": data.get("sender", "Authorized-Node"),
        "message": data.get("message", "")
    }
    mesh_logs.append(entry)
    return jsonify({"status": "SYNCED", "entry": entry})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
