# Module 1

## Who I am
> I am Maksym Sukhonosov, I am 21. My aim is to complete Bachelor of Science: Digitale Technologien in HSBI in order to become a skilled programmer


## My pod
> I work with Julius Zuekler, currently there are no projects to present.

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
## Learning Goals

> **How to use the learning goals.** Copy the module's learning goals from the course workbook into the block below. Keep the `LG1`, `LG2`, … IDs and a one-word keyword. In each task, write `Proves: LG2` (or link to `[LG2](#lg2)`) so you can find the evidence quickly at checkpoint time. In the **Evidence** line under each goal, link to the task that proves it.

<a id="lg1"></a>
### LG1 — `<keyword>`

<copy the goal here>

**Evidence:** [Task Inspirations](#task-inspirations)

<a id="lg2"></a>
### LG2 — `<keyword>`

<copy the goal here>

**Evidence:** [Task Personal Profile](#task-personal-profile)

<a id="lg3"></a>
### LG3 — `<keyword>`

<copy the goal here>

**Evidence:** [Task What is IoT](#task-what-is-iot)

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
