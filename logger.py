import csv
import datetime
import subprocess
import time
import os
from plyer import notification
import winsound # For Windows beep sound

LOG_FILE = "wifi_log.csv"
ALERT_THRESHOLD = 30  # % signal strength

def get_signal_strength():
    try:
        result = subprocess.check_output(
            ["netsh", "wlan", "show", "interfaces"],
            shell=True
        ).decode("utf-8", errors="ignore")
        for line in result.split("\n"):
            if "Signal" in line:
                strength = int(line.split(":")[1].replace("%", "").strip())
                return strength
    except Exception as e:
        print("Error getting signal:", e)
    return None

def send_alert(strength):
    """Send desktop notification + sound when signal is weak"""
    notification.notify(
        title="⚠ Weak Wi-Fi Signal",
        message=f"Signal dropped to {strength}%. Please check your connection.",
        timeout=3
    )
    # Beep alert (frequency, duration)
    winsound.Beep(1000, 500)

def log_signal(interval=5):
    """Logs Wi-Fi signal strength every `interval` seconds"""
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Timestamp", "SignalStrength"])

    while True:
        strength = get_signal_strength()
        if strength is not None:
            # Log data
            with open(LOG_FILE, "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), strength])
            print(f"Logged: {strength}%")

            # Check for alert condition
            if strength < ALERT_THRESHOLD:
                send_alert(strength)
        else:
            print("No signal detected.")
        time.sleep(interval)
