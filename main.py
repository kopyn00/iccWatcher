import logging
import threading
import os
from dotenv import load_dotenv

from trains_config import trains_config
from monitor_playwright import monitor_train

# Discord webhook
load_dotenv()

webhook_url = os.getenv("DISCORD_WEBHOOK_URL")

if not webhook_url:
    raise RuntimeError("Brak zmiennej środowiskowej DISCORD_WEBHOOK_URL")

# Lista pociągów do monitorowania
selected_trains = ["IC_1","IC_2"]

# Konfiguracja logowania
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("train_availability.log"),
        logging.StreamHandler()
    ]
)

# Start wątków monitorujących
threads = []

for train_name in selected_trains:
    if train_name in trains_config:
        config = trains_config[train_name]
        thread = threading.Thread(
            target=monitor_train,
            args=(config, config["date"], webhook_url)
        )
        thread.start()
        threads.append(thread)
    else:
        logging.error(f"Pociąg {train_name} nie został znaleziony w konfiguracji.")

# Utrzymanie działania wątków
for thread in threads:
    thread.join()