import os
import requests

API = "https://swiftedge.uk/api/v1/snapshot?market=gold"
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT = os.getenv("TELEGRAM_CHAT_ID")

def send(msg):
    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        json={"chat_id": CHAT, "text": msg},
        timeout=20
    ).raise_for_status()

def main():
    data = requests.get(API, timeout=20).json()

    price = data.get("price")
    if not price:
        print("Prezzo non disponibile", data)
        return

    msg = (
        "🟡 GOLD FLOW PRO\n"
        f"Gold perpetual price: {price}\n"
        "📊 Dati SwiftEdge aggiornati\n"
        "⚠️ Futures perpetual, non prezzo spot XAUUSD"
    )

    send(msg)
    print("Messaggio inviato")

if __name__ == "__main__":
    main()
