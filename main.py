
import os
import requests

def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    print("TOKEN exists:", bool(token))
    print("CHAT_ID exists:", bool(chat_id))

    if not token or not chat_id:
        raise RuntimeError("Telegram secrets are missing from GitHub Actions")

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    response = requests.post(
        url,
        json={
            "chat_id": chat_id,
            "text": "✅ GOLD FLOW PRO - Telegram connection successful!"
        },
        timeout=20
    )

    print("Telegram status:", response.status_code)
    print("Telegram response:", response.text)
    response.raise_for_status()

if __name__ == "__main__":
    main()
