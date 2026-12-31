import os
import requests

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def main():
    print("TOKEN exists:", bool(TOKEN))
    print("CHAT_ID exists:", bool(CHAT_ID))

    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is empty")

    if not CHAT_ID:
        raise RuntimeError("TELEGRAM_CHAT_ID is empty")

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    response = requests.post(
        url,
        json={
            "chat_id": CHAT_ID,
            "text": "✅ GOLD FLOW PRO: Telegram connection test successful!"
        },
        timeout=20
    )

    print("Telegram response:", response.text)
    response.raise_for_status()

if __name__ == "__main__":
    main()
