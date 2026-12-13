# Module 6 — `<Industrial Protocols & Edge Bridging: Modbus, OPC-UA & RS-485>`

## Learning Goals

<a id="lg1"></a>
### LG1 — `<Fieldbus>`

<Place fieldbus protocols (Modbus RTU/TCP, OPC-UA, CAN, EtherCAT, TSN) on the layers and justify one choice per job.>

**Evidence:** [Task 1](#task-1)

<a id="lg2"></a>
### LG2 — `<why_this_what_that>`

<Explain determinism: why a motion-control loop cannot run over ordinary Wi-Fi/TCP, and what EtherCAT and TSN change.>

**Evidence:** [Task 2](#task-2)

<a id="lg3"></a>
### LG3 — `<three_translations>`

<Explain the wrapper as three translations - register → named field, polling → publish, device → topic - and say what it loses.>

**Evidence:** [Task 3](#task-3)

<a id="lg4"></a>
### LG4 — `<Bridging>`

<Build a Modbus → MQTT bridge against a simulated meter.>

**Evidence:** 

<a id="task-1"></a>
## Task 1 — `<Place the protocols>`

> Job 1: log temperature and power every 5 s for a cloud dashboard.
> Job 2: emergency-stop a blade and keep two conveyor axes in step.
> The menu: Wi-Fi + MQTT · TCP/IP + JSON · RS-485 + Modbus · CAN / EtherCAT · OPC-UA.

> Round 1: 
> Job 1 → Wi-Fi + MQTT, because 5 s is slow and MQTT is made for pushing data to a cloud dashboard.

> Round 3:

> Protocol -> Where it lives -> Determinism -> Best fit
Modbus RTU	                        Serial wire (RS-485), field devices ↔ PLC/controller	? (polling; no hard guarantee I can verify)	    ?
Modbus TCP	                        Ethernet, PLC <-> SCADA/HMI	                            ?	                                            ?
OPC-UA	                            Plant/IT gateway, SCADA <-> cloud/IT systems	? (not a motion bus, so likely none)	Gateway role (neither job directly)
CAN / CANopen	Machine/vehicle bus, many small nodes (sensors, small axes)	        ? (arbitration-based; soft?)                            ?
EtherCAT	                        Servo/motion bus, 16 axes in lockstep	        Hard, cycle-synchronous                                 Job 2
TSN	            ? (Ethernet with time-scheduled traffic — switch or bus? unsure)	? (hard, time-scheduled?)                               ?
MQTT	        Cloud/edge broker, often over Wi-Fi	                                ? (none by design — publish/subscribe)	                Job 1

> a more readable table can be found at Julius's repository or at ./pictures
**Proves:** [LG1](#lg1)

<What you did, why, and the evidence (measurement, screenshot, code, link).>

<a id="task-2"></a>
## Task 2 — `<Argue the seam>`

> proven in ./pictures
**Proves:** [LG2](#lg2)

<What you did, why, and the evidence.>

<a id="task-3"></a>
## Task 3 — `<Touch the bus>`

>What travels on the wire that the video never draws?

>The raw binary PDU itself: function code + data, with no "meaning" attached. What travels on the wire is only a sequence of bytes—03 means "read holding registers," but the byte itself doesn't carry the label "temperature" or "power." That meaning is an agreement between the two devices' register maps, and it never appears in the video's animation or the wire. Additionally, there are the silent CRC check bits for RTU (2 bytes) or the MBAP header for TCP (7 bytes of transaction ID, protocol ID, length, unit ID)—the video typically draws "address/function/data" but the actual wire also carries error-checking or transport-wrapper overhead.

>Who decides the meaning of a bit—the device or the reader?

>The slave device (and its documentation/manual) decides, not the Modbus protocol. Modbus defines four data tables (coils, discrete inputs, input registers, holding registers), but which register address stores temperature and which stores power is entirely up to the device manufacturer's register map. The reader (master) only knows "I'm reading holding register 40001"; whether that 16-bit value means °C or kW depends on what the slave device says in its documentation. This is precisely the source of the common Modbus pitfall "reading one register off".

**Proves:** [LG3](#lg3), [LG4](#lg4)

<What you did, why, and the evidence.>

<a id ="task-4"></a>
## Task 4 - `<Simulate the bridge>`

> proven via bridge.png and bridgeMosquitto.png. 

## Reflection

<a href="/Reflections/ref06.md">see ref06.md</a>

> A module can span several sessions; link each reflection that belongs to this module.
