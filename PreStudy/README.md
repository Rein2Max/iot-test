# Pre-study (optional)

## Task Pre-study notes

> Q&A:
> 1. Harvestimate Smart Planter is the most compelling project - it is an interesting project that is also practical at home. It can be used at home, in 
> balcony in particular, or it can be used by skilled gardeners to simplify their work.
> 2. Simply put, an IP address is just like a house address - 192.168.0.1 is a computer's local IP address, similar to Sample Street 11, 28001 Madrid.
> Practical Example: (132.10.55.2 = Company.Country.Department.User). IP addresses are represented in different formats. A common IP Version 4 is represented
> as a 32-bit 4 digit number.
> Subnets mask is somewhat of a rule - let 192.168.0.1 be an IP and a subnets mask 255.255.255.0. This means let the first three digits be a network (/24),
> while the remaining 8 bits will be the devices that inhabit the network.
> To answer why two devices cannot have the same IP on the same local subnet: an IP is a unique address that describes a device inhabiting the network, usually
> needed to find the MAC-address of the device (a "serial number" of a network card). If two devices have the same IP-address, it leads to the conflict, where
> the packets will just be sent randomly from one device to another sharing that same IP address. 
> 3. A rigid layer is optimised for big data. In IoT the data is the size of a crumble, an the overhead from headers consumes almost everything.
> Consequently, boundaries are "BOUND" to be broken, compressing headers and adding some other layer tricks - formally "incorrect", but irl essential for
> battery life, speed, and communication range
> 4. An MQTT broker is a simple protocol makes maintainability far easier than with multiple HTTP requests. The connection is set according to star Topology:
>               Device
>                  |
>                  |
>                  v
> Device ------> Switch <------ Device
>                  ^
>                  |
>                  |
>               Device
> making it much easier to maintain it. With HTTP multiple devices make multiple unnecessary calls:
> Sensor1 --> HTTP --> Display1
> Sensor1 --> HTTP --> Display2
> Sensor1 --> HTTP --> Display3
> Sensor2 --> HTTP --> Display1
> Sensor2 --> HTTP --> Display2
>...
> 5. No, you cannot directly do it. Private IP addresses are not accessible. Both networks are behind the NAT of their respective home routers
> Nebula and Yggdrasil are the tools that solve the problem of creating a new virtual local Network (overlay mesh network) - and that's where you can
> easily ping someone else's computer. 
## Task Datasheet reading

## Task Simulation

## Task Project abstract
