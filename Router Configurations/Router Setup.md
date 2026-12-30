# Connecting two LANs with RIPv2

I connected two routers over a serial WAN link in Packet Tracer and used RIPv2 to advertise the LAN behind each router. The key troubleshooting question was whether each side had a return route, not just a working cable.

![Packet Tracer topology with two routers and their local networks](https://github.com/user-attachments/assets/d2c37e7a-b7a9-4727-856f-bd009a8f6b3a)

## Physical link

I powered down both simulated routers, installed the serial interface cards and connected the routers with a serial cable. I used Ethernet between the routers and switches.

On this back-to-back serial link, the **DCE** (data communications equipment) end supplies the clock signal. The **DTE** (data terminal equipment) end uses that signal to stay synchronized. If the line protocol stays down, the first things to check are the DCE end's clocking, the interface state and matching encapsulation.

![Serial connection in the lab](https://github.com/user-attachments/assets/ecb9c41b-90e4-47ab-ba06-790a49033957)

## Addressing

I assigned router interface addresses before configuring the PCs. Each PC uses the router interface on its own LAN as its default gateway. The two serial interfaces need addresses in the same transit subnet.

![Router addressing in Packet Tracer](https://github.com/user-attachments/assets/1c7c882f-2491-40d6-99bd-a922ea4b563e)

<details>
<summary>Host and gateway configuration screenshots</summary>

![Endpoint addressing example](https://github.com/user-attachments/assets/7f607a18-5363-43ad-9f4e-0129c4098c85)

![First host configuration view](https://github.com/user-attachments/assets/3fca985b-a161-49a7-9507-0e19e97c72f2)

![Second host configuration view](https://github.com/user-attachments/assets/68e40929-1568-455e-89f9-3d618276937e)

</details>

## Routing and verification

I configured RIPv2 on each router for the transit network and the local LAN. A directly connected route tells a router about its own LAN. The remote LAN needs a learned route.

![RIPv2 configuration from the lab](https://github.com/user-attachments/assets/82143cc7-e3f9-4234-9ca2-44ae707459e2)

| Check | What I look for |
| --- | --- |
| `show ip interface brief` | The relevant LAN and serial interfaces are up/up. |
| `show ip protocols` | RIP is active for the intended networks and uses version 2. |
| `show ip route` | Each router has its connected networks and an `R` entry for the other LAN, with the neighboring router as next hop. |
| Client test | Check the local gateway before testing a remote host. Check the reverse route if replies do not return. |

The screenshots document the setup. The route and client checks above describe how to verify it. This write-up does not include a saved route-table dump for both routers.

[Back to the labs](../README.md)
