import random, threading, time
from pymodbus.datastore import ModbusSequentialDataBlock, ModbusSlaveContext, ModbusServerContext
from pymodbus.server import StartTcpServer

store = ModbusSlaveContext(hr=ModbusSequentialDataBlock(0, [230, 15, 3450] + [0] * 7))
context = ModbusServerContext(slaves=store, single=True)

def update():
    while True:
        time.sleep(1)
        voltage = int(230 + random.uniform(-3, 3))
        current = int(15 + random.uniform(-1, 2))
        store.setValues(3, 0, [voltage, current, voltage * current])

threading.Thread(target=update, daemon=True).start()
print("meter on 0.0.0.0:5020")
StartTcpServer(context=context, address=("0.0.0.0", 5020))