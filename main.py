import sys
import requests
from bs4 import BeautifulSoup
from telegram import Bot
import time

# =========================
# CONFIG
# =========================
TOKEN = "8493864249:AAEsh3xxcclyFt7IdAPffSxGu4R3hihAgHs"
CHAT_ID = "1122971045"
URL = "https://in.bookmyshow.com/movies/coimbatore/coolie/buytickets/ET00395817/20250814"
CHECK_INTERVAL = 60  # in seconds

# Patch for imghdr missing in Python 3.13+
if sys.version_info >= (3, 13):
    import types
    imghdr = types.ModuleType("imghdr")
    def what(file, h=None):
        return None
    imghdr.what = what
    sys.modules["imghdr"] = imghdr

bot = Bot(token=TOKEN)

def check_tickets():
    try:
        response = requests.get(URL)
        soup = BeautifulSoup(response.text, "html.parser")
        if "BOOK" in soup.text.upper():
            bot.send_message(chat_id=CHAT_ID, text="🎟 Tickets available! Book now:\n" + URL)
            return True
        else:
            print("Not yet available...")
            return False
    except Exception as e:
        print(f"Error: {e}")
    return False

if __name__ == "__main__":
    bot.send_message(chat_id=CHAT_ID, text="✅ Ticket Watcher Started!")
    while True:
        if check_tickets():
            break
        time.sleep(CHECK_INTERVAL)
