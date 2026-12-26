
import os
import requests

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

API_URL = "https://swiftedge.uk/api/v1/snapshot?market=gold"

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    response = requests.post(
        url,
        json={
            "chat_id": TELEGRAM_CHAT_ID,
            "text": message
        },
        timeout=20
    )
    response.raise_for_status()

def get_gold_data():
    response = requests.get(API_URL, timeout=20)
    response.raise_for_status()
    return response.json()

def main():
    if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
        raise RuntimeError("Telegram secrets missing")

    data = get_gold_data()

    price = (
        data.get("price")
        or data.get("last_price")
        or data.get("mark_price")
    )

    if price is None:
        send_telegram(
            "⚠️ GOLD BOT\nAPI connected, but price field not found.\n"
            + str(data)[:3000]
        )
        return

    message = (
        "🟡 GOLD XAUUSD\n\n"
        f"Price: {price}\n\n"
        "⏳ Waiting for verified trading conditions.\n"
        "⚠️ Experimental bot, not financial advice."
    )

    send_telegram(message)

if __name__ == "__main__":
    main()
