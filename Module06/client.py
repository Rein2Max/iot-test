from pymodbus.client import ModbusTcpClient
c = ModbusTcpClient("localhost", port=5020); c.connect()
print(c.read_holding_registers(0, count=3, slave=1).registers)