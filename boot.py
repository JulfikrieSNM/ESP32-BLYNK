import network
import urequests
import time
from machine import Pin

# === WiFi Credentials ===
WIFI_SSID = "YourWiFiName"
WIFI_PASS = "YourWiFiPassword"

# === Blynk Credentials ===
BLYNK_AUTH = "YourAuthToken"
BLYNK_URL = "http://blynk.cloud/external/api"

# === Hardware Setup ===
led = Pin(2, Pin.OUT)  # GPIO2 = D2 (on-board LED or external LED)

# === Connect to WiFi ===
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(WIFI_SSID, WIFI_PASS)

print("Connecting to WiFi...")
while not wifi.isconnected():
    time.sleep(1)
print("Connected:", wifi.ifconfig())

# === Function to Get Button State from Blynk ===
def get_blynk_data():
    try:
        url = f"{BLYNK_URL}/get?token={BLYNK_AUTH}&V0"  # V0 from Blynk Console
        response = urequests.get(url)
        value = response.text.strip("[]")
        response.close()
        return value
    except:
        return None

# === Main Loop ===
while True:
    btn_state = get_blynk_data()
    print("Button:", btn_state)
    if btn_state == "1":
        led.value(1)   # LED ON
    else:
        led.value(0)   # LED OFF
    time.sleep(2)
