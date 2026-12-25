"""Бот Informle Store: открывает мини-апп. Нужен только Python 3.8+, без библиотек."""
import json
import os
import time
import urllib.request

# Впишите свои значения (или задайте переменные окружения BOT_TOKEN и WEBAPP_URL)
TOKEN = os.environ.get("BOT_TOKEN", "9122196980:AAE2PEiNFSC5-AQgmJXjCLm5BUWgbCkaJd4")
URL = os.environ.get("WEBAPP_URL", "https://maksradetskiy14-arch.github.io/informle/")


def api(method, **params):
    request = urllib.request.Request(
        f"https://api.telegram.org/bot{TOKEN}/{method}",
        data=json.dumps(params).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=40) as response:
        return json.load(response)["result"]


def main():
    # Кнопка «Магазин» рядом с полем ввода
    api("setChatMenuButton",
        menu_button={"type": "web_app", "text": "Магазин", "web_app": {"url": URL}})
    print("Бот запущен")
    offset = 0
    while True:
        try:
            for update in api("getUpdates", offset=offset, timeout=30):
                offset = update["update_id"] + 1
                message = update.get("message", {})
                if message.get("text", "").startswith("/start"):
                    api("sendMessage",
                        chat_id=message["chat"]["id"],
                        text="❄ Informle Store\nTON и Telegram Stars в одном магазине.",
                        reply_markup={"inline_keyboard": [[
                            {"text": "Открыть магазин", "web_app": {"url": URL}}
                        ]]})
        except Exception as error:
            print("Ошибка:", error)
            time.sleep(3)


if __name__ == "__main__":
    main()
