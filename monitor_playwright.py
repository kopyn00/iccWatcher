import logging
import json
import time
from playwright.sync_api import sync_playwright

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("train_availability.log"),
        logging.StreamHandler()
    ]
)

def check_train_availability(IC, date, time_start, time_end, start_station, end_station):
    """ Fetch train availability using GUI-based Chromium via Playwright. """
    url = (
        f'https://api-gateway.intercity.pl/availability/frequency/IC/{IC}/'
        f'{date}T{time_start}:00/{date}T{time_end}:00/{start_station}/{end_station}/'
    )
    logging.info(f"Checking availability for IC {IC}: {url}")

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False, args=["--window-position=-32000,-32000"])
            page = browser.new_page()
            page.goto(url, timeout=15000)
            content = page.inner_text('body')
            browser.close()

            data = json.loads(content)
            
            common_c2 = next((item['noOfAvailableSpots'] for item in data['CLASS2'] if item['type'] == 'COMMON' and item['serviceType'] == 'SEAT'), None)
            bike_c2 = next((item['noOfAvailableSpots'] for item in data['CLASS2'] if item['type'] == 'BIKE' and item['serviceType'] == 'SEAT'), None)
            common_c1 = next((item['noOfAvailableSpots'] for item in data['CLASS1'] if item['type'] == 'COMMON' and item['serviceType'] == 'SEAT'), None)

            return json.dumps({
                "Class 2 seats (COMMON)": common_c2,
                "Class 2 seats (BIKE)": bike_c2,
                "Class 1 seats (COMMON)": common_c1
            }, indent=4)

    except Exception as e:
        logging.error(f"Playwright error: {e}")
        return None

def send_message_to_discord(webhook_url, message):
    """ Sends a notification to Discord. """
    import httpx
    data = {"content": message}
    headers = {"Content-Type": "application/json"}

    try:
        with httpx.Client(timeout=10, verify=False) as client:
            response = client.post(webhook_url, json=data, headers=headers)
            if response.status_code == 204:
                logging.info("Message successfully sent to Discord.")
            else:
                logging.error(f"Failed to send message to Discord. Status code: {response.status_code}, response: {response.text}")
    except httpx.RequestError as e:
        logging.error(f"Error communicating with Discord: {e}")

def monitor_train(train_config, date, webhook_url):
    """ Monitors train availability and sends updates to Discord. """
    previous_message = None

    while True:
        result = check_train_availability(
            train_config["IC"],
            date,
            train_config["time_start"],
            train_config["time_end"],
            train_config["start_station"],
            train_config["end_station"]
        )

        if result is None:
            logging.warning(f"No data available for IC {train_config['IC']}.")
        else:
            message = (
                f"@here\n"
                f"```IC {train_config['IC']} ({train_config['start_station_name']} -> {train_config['end_station_name']})\n"
                f"Date: {date}\n"
                f"Time: {train_config['time_start']} - {train_config['time_end']}\n"
                f"Availability:\n{result}```"
            )
            if message != previous_message:
                logging.info("Wysyłam powiadomienie do Discorda...")
                send_message_to_discord(webhook_url, message)
                previous_message = message
            else:
                logging.info("Brak zmian w dostępności, nie wysyłam powiadomienia.")

        time.sleep(60)