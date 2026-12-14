import network
import time
from machine import Pin
from umqtt.simple import MQTTClient

# ========== Configuration (modify to your environment) ==========
WIFI_SSID = "iotempire09"
WIFI_PASS = "Perry123Platypus"
MQTT_BROKER = "192.168.14.1"   # Broker IP or domain
MQTT_PORT = 1883
CLIENT_ID = "m5sticks3"

TOPIC_PUB = b"m5stick/button"   # Publish button state
TOPIC_SUB = b"m5stick/led"      # Subscribe to LED commands
# ================================================================

# Hardware initialization
led = Pin(19, Pin.OUT, value=0)          # Red LED, initially off
btn_a = Pin(37, Pin.IN, Pin.PULL_UP)     # Button A, active low

# WiFi connection
sta = network.WLAN(network.STA_IF)
sta.active(True)
sta.connect(WIFI_SSID, WIFI_PASS)
while not sta.isconnected():
    time.sleep(0.2)
print("WiFi connected:", sta.ifconfig()[0])

# MQTT callback: receive LED commands
def on_message(topic, msg):
    print("Received:", topic, msg)
    if topic == TOPIC_SUB:
        if msg == b"ON":
            led.value(1)
        elif msg == b"OFF":
            led.value(0)

# Connect to MQTT
client = MQTTClient(CLIENT_ID, MQTT_BROKER, port=MQTT_PORT, keepalive=60)
client.set_callback(on_message)
client.connect()
client.subscribe(TOPIC_SUB)
print("MQTT connected, subscribed:", TOPIC_SUB)

# Main loop: detect button, publish state, check messages
last_state = None
while True:
    # Button A is active low: pressed = 0
    current = 0 if btn_a.value() == 0 else 1
    if current != last_state:
        payload = b"pressed" if current == 0 else b"released"
        client.publish(TOPIC_PUB, payload)
        print("Published:", payload)
        last_state = current

    # Non-blocking check for subscription messages
    client.check_msg()
    time.sleep_ms(50)