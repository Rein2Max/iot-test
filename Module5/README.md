# Module 5 — `<Wireless Technologies & ESP-NOW Micro-Networking>`

## Study log
> Regarding <lg1>
> 2.4 Ghz is a trashy Wi-fi Network, with the advantage of extending the connection a bit farther from the router, which lets iot devices benefit more, while 5 Ghz is a network, which is faster
> but does not have a broader network signal - it is better for downloading large amounts of data, gaming or watching television without any interruption.
> LORA is nowadays one of the perfect solutions to IoT as it allows a large range at the cost of having a very small bandwidth.
> link budget for LORA has the largest decibels out of all networking solutions

> Answering <a id ="proof1"><task-1></a>:
> What LoRa buys & pays:

> Buys: Huge link budget (~154–157 dB) → very long range (km to tens of km) and strong penetration.
> Pays: Extremely low data rate (0.3–27 kbps) and narrow bandwidth — only tiny packets, no audio/video.

> Link budget:

> What it does: Total allowed path loss = transmit power minus receiver sensitivity; sets max range.
> Compute: Link Budget = Tx Power − Rx Sensitivity (+ antenna gains − losses).
> Why LoRa special: Chirp Spread Spectrum + adjustable Spreading Factor lets you "dial" more budget (higher SF = more range, lower data rate); 
> budget is so large you can spend excess on lower power or cheaper antennas.

> ESP-NOW's problem:

> The problem it doesn't have: The "range vs. data rate" trade-off. ESP-NOW doesn't force you to sacrifice speed for distance the way LoRa does; 
> it runs at Wi-Fi speeds (up to 250 kbps) without needing a router or IP stack .

> The problem it hands you instead: Severely limited range. ESP-NOW is a 2.4 GHz short-range protocol, 
> typically reliable only up to 200–300 m outdoors (often much less indoors), and it degrades sharply beyond that .

> Where the 155 dB budget goes (losses & gains):

> Gains: Transmit antenna gain + receive antenna gain (both add to the budget) .

> Losses it must "pay": Free-space path loss (distance + frequency), plus real-world losses like foliage/obstruction attenuation, 
> multipath fading, and cable/connector losses. 
> In LoRa, the narrow bandwidth and high spreading factor push receiver sensitivity very low (down to −137 dBm), 
> which is what "creates" most of that large budget in the first place .

## Learning Goals

<a id="lg1"></a>
### LG1 — `<SlowInternet>`

<Place the bands and their costs: 2.4 GHz vs sub-GHz, range, duty cycle, interference.>

**Evidence:** [Task 1](#task-1)

<a id="lg2"></a>
### LG2 — `<Radio>`

<Choose a radio per greenhouse job and defend each choice in one sentence.>

**Evidence:** [Task 2](#task-2)

<a id="lg3"></a>
### LG3 — `<ESP-NOW>`

<Send ESP-NOW frames and name what the stack skipped.>

**Evidence:** [Task 3](#task-3)

<a id="lg4"></a>
### LG4 — `<MQTTBridge>`

<Bridge ESP-NOW into MQTT and measure the difference against Wi-Fi/MQTT.>

**Evidence:** 

<a id="task-1"></a>
## Task 1 — `<Answer the challenge>`

**Proves:** [LG1, LG2](#lg1 #lg2)

> Answer is found in Study Log: #proof1

<a id="task-2"></a>
## Task 2 — `<short title>`

**Proves:** [LG2](#lg2), [LG4](#lg4)

> proof is in screenshots at ./pictures
> The task was successful, with only a couple of issues there and there but overall no issues at hand.

<a id="task-3"></a>
## Task 3 — `<short title>`

**Proves:** [LG3](#lg3)

> The task was successfully made. We have a picture where we connect to M5 Sticks together and send all the information between each other

## Reflection

<a href="">
