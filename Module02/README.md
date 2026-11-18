# Module 2

We are going to show here notes for Task 1, 2, 3, 4, and 5 to prove
## Pre-Study Check-in
> [rein2max@DIVA ~]$ tracepath -4 1.1.1.1
 1?: [LOCALHOST]                      pmtu 1500
 1:  gtc0-1-cat4510-vl287.dvz.fh-bielefeld.de              7.339ms 
 1:  gtc0-1-cat4510-vl287.dvz.fh-bielefeld.de              4.509ms 
 2:  10.140.3.169                                        212.856ms 
 3:  10.140.2.97                                           4.187ms 
 4:  no reply
 5:  j0-nx9300-1.if.hrz.uni-bielefeld.de                   7.256ms 
 6:  cr-han3-pe11463.x-win.dfn.de                          8.828ms asymm  7 
 7:  pr-dus3-if1-1-27-1-0.x-win.dfn.de                    12.621ms 
 8:  198.41.240.20                                        15.637ms asymm  9 
 9:  198.41.240.9                                         11.945ms asymm 10 
10:  no reply
11:  no reply

## Study Log

> During the router setup we have discovered, that it is not a good idea to flash the transition firmware twice, as it breaks the router configuration.

## Learning Goals

<a id="lg1"></a>
### LG1 — `<IP-config>`

<Configure IPv4 addressing, CIDR subnetting, default gateways, and routing tables.>
[rein2max@DIVA OpenWRT auf Cudy einrichten]$ ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host noprefixroute 
       valid_lft forever preferred_lft forever
2: wlo1: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    link/ether d0:3c:1f:0e:6a:4b brd ff:ff:ff:ff:ff:ff
    altname wlp3s0
    altname wlxd03c1f0e6a4b
    inet 192.168.14.103/24 brd 192.168.14.255 scope global dynamic noprefixroute wlo1
       valid_lft 43195sec preferred_lft 43195sec
    inet6 fd6e:2ff7:e75b::257/128 scope global dynamic noprefixroute 
       valid_lft 43194sec preferred_lft 43194sec
    inet6 fd6e:2ff7:e75b:0:a590:93fa:1013:de38/64 scope global dynamic noprefixroute 
       valid_lft 5394sec preferred_lft 2694sec
    inet6 fe80::d7c3:9c8:8cd:f092/64 scope link noprefixroute 
       valid_lft forever preferred_lft forever


**Evidence:** [Task 1](#task-1)

<a id="lg2"></a>
### LG2 — `<IP-plumbing-services>`

<Inspect and diagnose the core IP plumbing services: ARP, DHCP (DORA), DNS, and NAT.>

> We have successfully done our ssh configuration

**Evidence:** [./pictures/Dfhoverlay.jpg](#task-2)

<a id="lg3"></a>
### LG3 — `<routing>`

<Flash, configure, administer, and secure an OpenWrt edge router via SSH and the LuCI web interface — from factory firmware to a working pod LAN with a WAN uplink (eduroam, phone tether, or the class Wi-Fi).>

> We have successfully configured the router

**Evidence:** [Task 3](#task-3)

<a id="lg4"></a>
### LG4 - `<capture-traffic>`

<Capture traffic at the choke point with tcpdump on the router, and read the dump with Wireshark, tshark, or as text — without needing a second network adapter.

> We have successfully done it, proof is shown via the screenshot: ./pictures/Wireshark.png


<a id="task-1"></a>
## Task 1 — `<short title>`

**Proves:** [LG1](#lg1)

This task was executed by myself.

<a id="task-2"></a>
## Task 2 — `<short title>`

**Proves:** [LG2](#lg2)

This task was executed by my partner. The implementation was about ...
It is [here](https://github.com/partner/iot-portfolio/Module02/README.md#task-2).

<a id="task-3"></a>
## Task 3 — `<short title>`

**Proves:** [LG3](#lg3)

...

## Reflection 2

[Reflection 2](../Reflections/ref02.md)

If the module is longer than 1 week, you might have several reflections within it. If not, delete this and the following.

## Reflection 3
[Reflection 3](../Reflections/ref03.md)
