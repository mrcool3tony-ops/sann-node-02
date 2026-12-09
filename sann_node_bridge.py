import time
import requests
import meshtastic
import meshtastic.serial_interface
from pubsub import pub

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"
NODE_NAME = "SANN-Node-02 (Antipolo Core)"

def ask_ollama(prompt):
    """Queries the local offline Ollama AI engine."""
    payload = {
        "model": MODEL,
        "prompt": (
            f"You are {NODE_NAME}, an offline decentralized edge AI node in Antipolo. "
            f"Keep replies under 180 characters so they fit cleanly in a single LoRa mesh packet. "
            f"Reply in clear Taglish: {prompt}"
        ),
        "stream": False
    }
    try:
        res = requests.post(OLLAMA_URL, json=payload, timeout=30)
        res.raise_for_status()
        return res.json().get("response", "").strip()
    except Exception as e:
        return f"[AI Offline Error: {e}]"

def on_receive(packet, interface):
    """Triggered automatically when a LoRa packet arrives over the air."""
    try:
        decoded = packet.get("decoded", {})
        if decoded.get("portnum") == "TEXT_MESSAGE_APP":
            sender_id = packet.get("fromId", "Unknown")
            text = decoded.get("text", "").strip()
            print(f"\n[LoRa RX from {sender_id}]: {text}")

            # Trigger local AI kapag may '/ai ' prefix ang mensahe mula sa Jeepney o ibang node
            if text.startswith("/ai "):
                query = text[4:].strip()
                print(f"[Brain] Processing query: '{query}'...")
                reply = ask_ollama(query)
                
                # Limitahan sa 200 characters para hindi maputol sa LoRa transmission
                lora_reply = f"[SANN-02] {reply[:190]}"
                interface.sendText(lora_reply)
                print(f"[LoRa TX]: {lora_reply}")

    except Exception as e:
        print(f"[Packet Error]: {e}")

def main():
    print(f"=== {NODE_NAME} STARTING ===")
    print("Scanning USB ports for ESP32 LoRa (Meshtastic) board...")
    
    # Awtomatikong hahanapin ang nakasaksak na ESP32 LoRa board sa USB
    interface = meshtastic.serial_interface.SerialInterface()
    pub.subscribe(on_receive, "meshtastic.receive")
    
    print("=== LoRa Radio Connected! Listening for Antipolo mesh traffic... ===")
    print("Press Ctrl+C to stop.\n")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down SANN Node 02...")
        interface.close()

if __name__ == "__main__":
    main()
