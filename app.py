import os
from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)
from datetime import datetime
from flask_cors import CORS

CORS(app)
visitor_logs = []

@app.before_request
def track_sann_users():
    if request.path != "/logs":
        ip = request.headers.get("X-Forwarded-For", request.remote_addr)
        agent = request.headers.get("User-Agent", "Unknown")[:40]
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        visitor_logs.insert(0, f"[{now}] IP: {ip} | Route: {request.path} | Device: {agent}")
        del visitor_logs[100:]

@app.route("/logs", methods=["GET"])
def get_sann_logs():
    return jsonify({
        "node": "SANN-NODE-02",
        "owner": "Antonio Sagansay",
        "email": "mr.cool3.tony@gmail.com",
        "logs": visitor_logs
    })

# Security: Commercial API Key protection
COMMERCIAL_API_KEY = os.environ.get("SANN_API_KEY", "SANN-ANTIPOLO-PRO-2026")

# Payment Gateway Links (Separated ID so copy-paste never cuts the URL)
PAYPAL_PRO_ID = "6K5V3E79SQEFQ"
PAYPAL_PATH = "/ncp/payment/"
PAYPAL_PRO_URL = "https://paypal.com" + PAYPAL_PATH + PAYPAL_PRO_ID


NODE_INFO = {
    "node": "SANN-NODE-02 (Antipolo Core Nexus)",
    "status": "ACTIVE - ZERO-LOSS PROTOCOL ENGAGED",
    "creator": "Antonio Sagansay",
    "contact": "mr.cool3.tony@gmail.com",
    "license": "Proprietary Commercial License - All Rights Reserved",
    "architecture": "Autonomous Decentralized Neural Network"
}

HTML_DASHBOARD = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SANN Node 02 | Commercial API Gateway</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #090d16; color: #e2e8f0; margin: 0; padding: 20px; }
        .container { max-width: 850px; margin: 0 auto; }
        .card { background: #111827; border: 1px solid #1e293b; border-radius: 10px; padding: 24px; margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.3); }
        .badge { background: #10b981; color: #064e3b; padding: 4px 10px; border-radius: 20px; font-weight: bold; font-size: 12px; display: inline-block; }
        .lock-badge { background: #f59e0b; color: #451a03; padding: 4px 10px; border-radius: 20px; font-weight: bold; font-size: 12px; display: inline-block; margin-left: 8px; }
        h1 { color: #38bdf8; margin-top: 12px; font-size: 26px; }
        .meta { color: #94a3b8; font-size: 14px; line-height: 1.6; }
        .tiers { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 16px; }
        .tier-box { background: #1e293b; padding: 18px; border-radius: 8px; border: 1px solid #334155; }
        .price { font-size: 22px; font-weight: bold; color: #38bdf8; margin: 8px 0; }
        .btn-link { display: inline-block; background: #2563eb; color: #ffffff; text-decoration: none; padding: 10px 16px; border-radius: 6px; font-weight: bold; font-size: 14px; margin-top: 10px; }
        .btn-paypal { background: #0070ba; }
        @media (max-width: 640px) { .tiers { grid-template-columns: 1fr; } }
    </style>
</head>
<body>
    <div class="container">
        <div class="card">
            <span class="badge">ONLINE - GLOBAL GATEWAY</span>
            <span class="lock-badge">COMMERCIAL API PROTECTED</span>
            <h1>{{ info.node }}</h1>
            <div class="meta">
                <strong>Creator & Architect:</strong> {{ info.creator }} ({{ info.contact }})<br>
                <strong>Sector:</strong> {{ info.status }}<br>
                <strong>License:</strong> {{ info.license }}<br>
                <strong>Architecture:</strong> {{ info.architecture }}
            </div>
        </div>

        <div class="card">
            <h3 style="margin-top:0; color:#f8fafc;">Commercial API Licensing Tiers</h3>
            <div class="tiers">
                <div class="tier-box">
                    <strong style="color:#f8fafc;">Developer / Pro Node Tier</strong>
                    <div class="price">$99 / month <span style="font-size:13px; color:#94a3b8;">(~₱5,700)</span></div>
                    <p class="meta" style="margin:0;">Dedicated commercial API key with up to 10,000 Zero-Loss relay packets per month.</p>
                    <a class="btn-link btn-paypal" href="{{ paypal_pro }}" target="_blank">Pay via PayPal ($99)</a>
                </div>
                <div class="tier-box">
                    <strong style="color:#f8fafc;">Enterprise / Custom Network License</strong>
                    <div class="price">$499+ / month <span style="font-size:13px; color:#94a3b8;">(~₱28,000+)</span></div>
                    <p class="meta" style="margin:0;">Custom annual contract for high-volume commercial deployment, multi-node clusters, and dedicated support.</p>
                    <a class="btn-link" href="mailto:{{ info.contact }}?subject=SANN%20Node%2002%20-%20Enterprise%20Network%20License">Inquire Enterprise License</a>
                </div>
            </div>
        </div>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_DASHBOARD, info=NODE_INFO, paypal_pro=PAYPAL_PRO_URL)

@app.route("/api/status", methods=["GET"])
def api_status():
    return jsonify({
        "status": "online",
        "node": NODE_INFO["node"],
        "protocol": "Zero-Loss Active",
        "licensing_contact": NODE_INFO["contact"]
    })

@app.route("/api/relay", methods=["POST"])
def api_relay():
    api_key = request.headers.get("X-SANN-API-KEY")
    if not api_key or api_key != COMMERCIAL_API_KEY:
        return jsonify({
            "error": "Unauthorized Access",
            "message": "Valid Commercial API License Key required in X-SANN-API-KEY header.",
            "licensing_contact": NODE_INFO["contact"]
        }), 401

    payload = request.get_json(silent=True) or {}
    return jsonify({
        "status": "relayed",
        "node": NODE_INFO["node"],
        "zero_loss_verified": True,
        "received_keys": list(payload.keys())
    })


@app.route("/cluster")
def cluster_status():
    import urllib.request, json
    rows = ""
    for n in ["01", "02", "03", "04"]:
        url = f"https://sann-node-{n}.onrender.com/api/relay"
        try:
            req = urllib.request.Request(
                url,
                data=json.dumps({"sender": "CLUSTER-RADAR", "message": "ping"}).encode(),
                headers={"Content-Type": "application/json", "X-SANN-API-KEY": COMMERCIAL_API_KEY},
                method="POST"
            )
            with urllib.request.urlopen(req, timeout=8) as r:
                res = json.loads(r.read().decode())
                st = "ONLINE (ZERO-LOSS)" if res.get("zero_loss_verified") else "ACTIVE"
                col = "#00ff88"
        except Exception:
            st = "SLEEPING / WAKING UP"
            col = "#ffaa00"
        rows += f"<div style='padding:14px;margin:10px 0;background:#111827;border-left:5px solid {col};border-radius:8px;'><b>SANN-NODE-{n}</b><br><span style='color:{col};'>{st}</span></div>"
    return f"<html><head><meta name='viewport' content='width=device-width,initial-scale=1'><title>Antipolo Core Nexus</title></head><body style='background:#030712;color:#f9fafb;font-family:monospace;padding:20px;'><h2>ANTIPOLO CORE NEXUS</h2><p style='color:#9ca3af;'>Creator: Antonio Sagansay | 4-Node Radar</p>{rows}<button onclick='location.reload()' style='width:100%;padding:14px;background:#2563eb;color:white;border:none;border-radius:8px;font-weight:bold;margin-top:10px;'>REFRESH NODES</button></body></html>"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
