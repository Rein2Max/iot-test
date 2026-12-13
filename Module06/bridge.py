import json, time
import paho.mqtt.client as mqtt
from pymodbus.client import ModbusTcpClient

mqttc = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
mqttc.connect("192.168.14.1", 1883)   # pod router's Mosquitto; use "localhost" if it runs here
modbus = ModbusTcpClient("localhost", port=5020)
modbus.connect()

while True:
    rr = modbus.read_holding_registers(0, count=3, slave=1)
    if not rr.isError():
        msg = {"voltage_v": rr.registers[0], "current_a": rr.registers[1],
               "power_w": rr.registers[2], "ts": time.time()}
        mqttc.publish("factory/meter/power", json.dumps(msg), qos=1)
        print("published", msg)
    time.sleep(2)