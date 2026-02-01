# TrainWatcher

TrainWatcher monitors the availability of PKP Intercity train connections and sends notifications (e.g. to Discord) when changes are detected.

---

## Supported environments

### Linux / Raspberry Pi (production)

Tested on:

* Raspberry Pi 4 Model B
* Debian GNU/Linux 12 (Bookworm)
* ARM64 architecture

### Windows (development)

* Windows 10 / 11
* Python 3.10+

---

## Installation – Linux / Raspberry Pi

An installation script is provided for Linux-based systems (including Raspberry Pi). It:

* creates a Python virtual environment,
* installs Python dependencies,
* installs Chromium for Playwright,
* installs **required system libraries for Chromium** (needed on headless Linux / ARM systems).

```bash
chmod +x install.sh
./install.sh
```

Internally, Playwright is installed with system dependencies:

```bash
python -m playwright install --with-deps chromium
```

This step is required on Raspberry Pi and minimal Linux systems, even when running Chromium in headless mode.

---

## Installation – Windows

On Windows, the installation script is **not used**.

1. Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install Python dependencies:

```powershell
pip install -U pip
pip install -r requirements.txt
```

3. Install Chromium for Playwright:

```powershell
python -m playwright install chromium
```

On Windows, Playwright does **not** require additional system dependencies.

---

## Configuration

### Environment variables

Create a `.env` file in the project root:

```env
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/XXX/YYY
```

The `.env` file is intentionally excluded from version control.

---

## Running the application

### Linux / Raspberry Pi (headless)

```bash
source .venv/bin/activate
xvfb-run -a python3 main.py
```

### Windows

```powershell
python main.py
```

---

## Notes

* On Raspberry Pi (ARM), Chromium requires additional system libraries; therefore `--with-deps` is mandatory.
* On Windows, Chromium works out of the box without extra dependencies.
* The application runs fully headless and does not require a graphical desktop environment.
