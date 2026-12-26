
import os
import json
import requests
from datetime import datetime, timezone

API = "https://swiftedge.uk/api/v1/snapshot?market=gold"
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT = os.getenv("TELEGRAM_CHAT_ID")
RR = 2.0

def telegram(text):
    if not TOKEN or not CHAT:
        raise RuntimeError("Telegram secrets mancanti")
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    r = requests.post(url, json={"chat_id": CHAT, "text": text}, timeout=20)
    r.raise_for_status()

def snapshot():
    r = requests.get(API, timeout=20)
    r.raise_for_status()
    return r.json()

def get_num(obj, *keys):
    for k in keys:
        v = obj.get(k)
        if isinstance(v, (int, float)):
            return float(v)
    return None

def analyze(data):
    # Campi documentati: controlliamo il formato reale
    # prima di generare un segnale.
    if not isinstance(data, dict):
        return None

    price = get_num(data, "price", "last_price", "mark_price")
    if not price or price <= 0:
        print("Prezzo non disponibile:", json.dumps(data)[:1500])
        return None

    book = data.get("order_book", {})
    if not isinstance(book, dict):
        book = {}

    imbalance = get_num(book, "imbalance", "bid_ask_imbalance")
    if imbalance is None:
        imbalance = get_num(data, "imbalance", "bid_ask_imbalance")

    # Evita segnali basati su campi non presenti.
    if imbalance is None:
        print("Order book imbalance non trovato. Nessun segnale.")
        return None

    if imbalance >= 0.25:
        direction = "BUY"
    elif imbalance <= -0.25:
        direction = "SELL"
    else:
        print("Order flow neutrale")
        return None

    # Livelli tecnici provvisori basati sul prezzo corrente.
    # Da validare con backtest prima di usare soldi reali.
    risk = price * 0.002
    if direction == "BUY":
        entry = price
        sl = price - risk
        tp = price + risk * RR
    else:
        entry = price
        sl = price + risk
        tp = price - risk * RR

    return {
        "direction": direction,
        "price": price,
        "entry": entry,
        "sl": sl,
        "tp": tp,
        "imbalance": imbalance
    }

def main():
    print("GOLD FLOW PRO avviato")
    data = snapshot()
    print(json.dumps(data)[:3000])

    signal = analyze(data)
    if not signal:
        print("Nessun segnale confermato")
        return

    msg = (
        "🟡 GOLD FLOW PRO\n\n"
        f"Signal: {signal['direction']}\n"
        f"Entry: {signal['entry']:.2f}\n"
        f"SL: {signal['sl']:.2f}\n"
        f"TP: {signal['tp']:.2f}\n"
        f"Order book imbalance: {signal['imbalance']:.3f}\n"
        "RR: 1:2\n"
        "Data: SwiftEdge Gold Perpetual\n"
        "⚠️ Segnale sperimentale, non garantito"
    )
    telegram(msg)
    print("Segnale Telegram inviato")

if __name__ == "__main__":
    main()
