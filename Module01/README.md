# Module 1

## Pre-Stydy artefact
> [rein2max@DIVA ~]$ tracepath -4  1.1.1.1
> 1?: [LOCALHOST]                      pmtu 1500
> 1:  gtc0-1-cat4510-vl287.dvz.fh-bielefeld.de              3.974ms 
> 1:  gtc0-1-cat4510-vl287.dvz.fh-bielefeld.de              3.237ms 
> 2:  10.140.3.169                                          4.207ms 
> 3:  10.140.2.97                                           4.090ms 
> 4:  no reply
> 5:  j0-nx9300-1.if.hrz.uni-bielefeld.de                   5.908ms 
> 6:  cr-han3-pe11463.x-win.dfn.de                          9.387ms asymm  7 
> 7:  pr-dus3-if1-1-27-1-0.x-win.dfn.de                    11.793ms 
> 8:  198.41.240.20                                        14.427ms asymm  9 
> 9:  198.41.240.13                                        15.216ms asymm 11 
> 10:  no reply

> Here it shows the path towards the cloudflare server from a private network, ending at 198.41.240.13, afterwards there will be nothing else traced

## Study log
> Task 1:
> <a id="ref1" href="https://www.youtube.com/watch?v=0aGqGKrRE0g">Reference 1: OSI-Model</a>
> <a id="ref2" href="https://en.wikipedia.org/wiki/OSI_model">Reference 2:</a>
> Task 2:
>  Based on our discussions, the TCP/IP model simplifies the OSI Model by aggregating Session, Presentation and Application Layers into ONE common Application Layer, while Data Link and Physical Layers belong to Network Access Layer.
> Task 3: Screenshot is in: ./pictures/
> Task 4: the button and LED are on the same board, but the signal took a round trip through the network because the firmware publishes the button press to the broker and subscribes to a separate topic for the LED, so the board talks to the broker, not directly to itself.
> Task 5: it allows for asynchronous communication and decouples message producers from consumers, enhancing scalability and flexibility in distributed systems. Its single point of failure typically lies in the message broker, which can disrupt message delivery if it fails; to mitigate this, implementing redundancy or failover mechanisms for the broker would be beneficial.
> Task 6: the cable is needless because the data was transfered to the stick, allowing the stick to work with the data afterwards
> Task 7: f each pod had invented its own topic names, the wildcard subscription (+/temp) would break, making it impossible to aggregate all sensor data from the room into a single, unified chart or heatmap.
> Task 10: 
> Person: Malik Yilmaz, field engineer, 7:15 a.m., walking into a district-heating substation.
> Stake: He can't tell whether the temperature reading is real or a dead sensor — and a burst pipe at −127 °C would look the same on the dashboard.
> Continuum: M5StickC (DS18B20 on GPIO32) —Wi-Fi 802.11→ classroom AP —IPv4/TCP→ Mosquitto broker at 192.168.114.1:1883 —MQTT→ Node-RED container —WebSocket→ browser gauge + +/temp chart.

> Weakest link: The broker (or the laptop running Node-RED). If the broker dies, the dashboard keeps showing the last value with no warning — it lies. Fix: Last Will + a stale-data indicator (Module 4).

> One sentence: "A basement sensor can tell the control room it's overheating without sending the reading through the internet — and the dashboard should say 'I don't know' when the link drops, not show yesterday's number."
## Learning Goals

> **How to use the learning goals.** Copy the module's learning goals from the course workbook into the block below. Keep the `LG1`, `LG2`, … IDs and a one-word keyword. In each task, write `Proves: LG2` (or link to `[LG2](#lg2)`) so you can find the evidence quickly at checkpoint time. In the **Evidence** line under each goal, link to the task that proves it.

<a id="lg1"></a>
### LG1 — `<Portfolio>`

## Class
> The class is all about learning the basics of networking, getting to know the OSI modell, and putting the knowledge in a practical exercise with
> the microcontroller provided by our teacher. The general idea of the course is that the grades are evaluated by how well we get to know the subject, which is proven by completing the course tasks and showing the evidence via the learning goals.

## Who I am
> I am Maksym Sukhonosov. I am 21. Before IoT I practiced a little with Sys admin basics and Programming in Python and C/C++. I also learned how client-server interact with each other, hence I know a thing or three on how networking works, what protocols there are and what their purpose is, how to use Wireshark etc.
> I once worked in a team where we built a microcontroller together using Arduino.
> In this class I expect to broaden my already existing knowledge and build a new system that not only will be done as some "small" project, but also
> that it will be of any use at home, or, even better, can be used for a commercial use (even though it is too ambitious as of right now)
 
## My pod
> I work with Julius Zuenkler, there is no specific project name we have currently thought of.


**Evidence:** [Task Inspirations](#task-inspirations)

<a id="lg2"></a>
### LG2 — `<Pub/Sub>`

> MQTT pub/sub uses a central broker (star topology) to route messages by hierarchical topics like home/kitchen/temp, with wildcards (+ for one level, # for all remaining) letting subscribers filter flexibly. This decouples publishers from consumers—neither knows the other's identity, location, or online status—so you can add, swap, or scale components without touching the rest. That decoupling is what keeps an IoT system maintainable.

**Evidence:** [Task Personal Profile](#task-personal-profile)

<a id="lg3"></a>
### LG3 — `<Node-RED>`

> it was proven in the Study Log Task 3-7

**Evidence:** [Task What is IoT](#task-what-is-iot)

<a id="lg4"></a>
### LG4 — `OTA`

> As in Learning Goal 3, the current learning goal was also proven in the Study Log under Tasks 6-7

**Evidence:** [Task What is IoT](#task-what-is-iot), Study log Tasks 6 and 10

<a id="lg5"></a>
### LG5 — `OSI/RFC`

> This learning goal was discussed under Study Log in tasks 1-2. There we talked briefly about the OSI model, how it works, what protocols belong to which layer, and why the TCP-modell is more preferred than the traditional OSI/ISO modell. 

<a id="lg6"></a>
### LG6 — `Story`

> The task 10 was written in the study log, hence the study goal was successful

**Evidence:** Study log Task 10 (Malik Yilmaz substation story)

<a id="task-inspirations"></a>
## Task Inspirations

**Proves:** [LG1](#lg1)

- Inspiration 1
- Inspiration 2

<a id="task-personal-profile"></a>
## Task Personal Profile

**Proves:** [LG2](#lg2)

<a id="task-what-is-iot"></a>
## Task What is IoT

**Proves:** [LG3](#lg3)

Domains and included areas:

-
-

Commonly used (data) protocols:

-
-

Typical devices (appliance or micro controller):

-
-

Challenges:

-
-

## Reflection 1

[Reflection 1](../Reflections/ref01.md)
