# Campus network in Cisco Packet Tracer

I planned four VLANs for **215 endpoints** and connected them to one router through an 802.1Q trunk. The router provides a gateway and a DHCP pool for each VLAN. The switch and router screenshots show all four VLANs on the trunk and all four subinterfaces up. The [recorded ping](#verification) shows four replies from the student gateway.

## Address plan

I used variable-length subnet masking (VLSM) and allocated the largest subnet first within `10.50.0.0/16`. Each subnet reserves its first usable address for the router. A /26 is just large enough for Staff: 64 addresses minus the network, broadcast and gateway leave 61 client addresses for 60 devices.

| VLAN | Group | Endpoints needed | Subnet | Gateway | DHCP range | Spare leases |
| ---: | --- | ---: | --- | --- | --- | ---: |
| 10 | Students | 120 | `10.50.0.0/25` | `10.50.0.1` | .2–.126 | 5 |
| 20 | Staff | 60 | `10.50.0.128/26` | `10.50.0.129` | .130–.190 | 1 |
| 30 | Admin | 25 | `10.50.0.192/27` | `10.50.0.193` | .194–.222 | 4 |
| 40 | Servers | 10 | `10.50.0.224/28` | `10.50.0.225` | .226–.238 | 3 |

The abbreviated ranges above all begin with `10.50.0`. The four pools can serve 228 clients if no other addresses are reserved. The block `10.50.0.240/28` is unallocated. Its addresses are separate from the 13 spare leases inside the four pools.

[Run the address-plan check](verify_plan.py) with `python3 verify_plan.py`. This validates the subnet math, not the running devices.

![Original subnet planning worksheet](https://github.com/user-attachments/assets/d7967f36-3929-42e1-932c-5392ee0bf166)

## Topology

![Packet Tracer topology with a router, an HQ switch and four example endpoints](https://github.com/user-attachments/assets/0931e59f-fd2a-48f4-8174-dd08cfb0dacb)

The simulated topology uses one example PC per VLAN. The host counts above are design requirements, not a claim that 215 PCs were deployed. A frame entering an access port belongs to one VLAN. On the uplink, the switch tags traffic for that VLAN so the router can use the matching subinterface.

## Switch

I created VLANs 10, 20, 30 and 40, assigned the four example PCs to separate access ports and used Fa0/24 as the router uplink. The following is a reconstruction of the four-port layout in the verification output.

```text
enable
configure terminal
vlan 10
 name Students
vlan 20
 name Staff
vlan 30
 name Admin
vlan 40
 name Servers
exit
interface fa0/1
 switchport mode access
 switchport access vlan 10
interface fa0/2
 switchport mode access
 switchport access vlan 20
interface fa0/3
 switchport mode access
 switchport access vlan 30
interface fa0/4
 switchport mode access
 switchport access vlan 40
interface fa0/24
 switchport mode trunk
end
show vlan brief
show interfaces trunk
```

![Switch VLAN creation](https://github.com/user-attachments/assets/1d700a2f-476e-44e6-80cf-d04815ed8603)

The access-port screenshot below shows a range example. The final `show vlan brief` output is the reference for the individual demo ports.

![Access-port configuration example](https://github.com/user-attachments/assets/6081bdfc-d05b-4a98-b558-c81217a4edb4)

![Fa0/1 through Fa0/4 assigned to separate VLANs and Fa0/24 trunking with 802.1Q](https://github.com/user-attachments/assets/d70fc23b-e802-4edb-857a-96cf1b602b65)

## Router

I enabled the physical interface and assigned each gateway to a tagged subinterface. The subinterface number matches the VLAN ID for readability. The `encapsulation dot1Q` command determines which tag the router uses.

```text
enable
configure terminal
interface GigabitEthernet0/0/0
 no shutdown
interface GigabitEthernet0/0/0.10
 encapsulation dot1Q 10
 ip address 10.50.0.1 255.255.255.128
interface GigabitEthernet0/0/0.20
 encapsulation dot1Q 20
 ip address 10.50.0.129 255.255.255.192
interface GigabitEthernet0/0/0.30
 encapsulation dot1Q 30
 ip address 10.50.0.193 255.255.255.224
interface GigabitEthernet0/0/0.40
 encapsulation dot1Q 40
 ip address 10.50.0.225 255.255.255.240
exit
```

![Physical interface configuration](https://github.com/user-attachments/assets/46198039-8f69-4ca3-b317-6a29420564f3)

![802.1Q subinterface configuration](https://github.com/user-attachments/assets/76b781cc-a0b5-4c38-9506-9aca288117ed)

## DHCP

I excluded the four gateway addresses before creating the pools. Each pool provides a default router on the same subnet as its clients.

```text
ip dhcp excluded-address 10.50.0.1
ip dhcp excluded-address 10.50.0.129
ip dhcp excluded-address 10.50.0.193
ip dhcp excluded-address 10.50.0.225
ip dhcp pool STUDENTS
 network 10.50.0.0 255.255.255.128
 default-router 10.50.0.1
 exit
ip dhcp pool STAFF
 network 10.50.0.128 255.255.255.192
 default-router 10.50.0.129
 exit
ip dhcp pool ADMIN
 network 10.50.0.192 255.255.255.224
 default-router 10.50.0.193
 exit
ip dhcp pool SERVERS
 network 10.50.0.224 255.255.255.240
 default-router 10.50.0.225
end
```

![Gateway exclusions on the router](https://github.com/user-attachments/assets/28552050-da0a-4cea-b87b-cc178ecdc1f6)

![DHCP pool configuration](https://github.com/user-attachments/assets/9a8a0574-d846-458c-81d8-180f66953ffe)

## Verification

| Check | Recorded result | What it establishes |
| --- | --- | --- |
| `show vlan brief` | Fa0/1 through Fa0/4 map to VLANs 10, 20, 30 and 40 respectively. | The four sample access ports belong to the planned VLANs. |
| `show interfaces trunk` | Fa0/24 shows 802.1Q trunking. All four project VLANs appear in the forwarding list. | The uplink carries the required VLANs. |
| `show ip interface brief` | Router subinterfaces .10, .20, .30 and .40 show `up/up`. | All four logical interfaces were active at capture time. |
| `ping 10.50.0.1` | 4 sent, 4 received, 0 lost. | The source PC could reach the Students gateway during this test. |

![Router subinterfaces showing all four gateway addresses and up/up status](https://github.com/user-attachments/assets/c59e1fcf-2e49-4306-95c8-e9008a4c3289)

![Packet Tracer PC showing four replies from 10.50.0.1](https://github.com/user-attachments/assets/451a673b-1e2f-4f73-af0e-5866a44f7ebb)

I used ping to test connectivity between VLANs in the simulation. The screenshot above shows the gateway test. It does not identify two client endpoints on different VLANs, so it cannot independently confirm the full routed path.

### How to verify the complete path

1. Set one Students PC and one Staff PC to DHCP. Run `ipconfig` on each and compare the address, mask and gateway with the table.
2. Check `show ip dhcp binding` on the router to match each PC to its lease. A configured pool alone does not prove a client received an address.
3. From each PC, ping its own gateway. Then ping the other PC's current address in both directions. Record the two addresses alongside the results.
4. If both local gateways respond but the remote host does not, check the host masks and default gateways, then compare the router's connected routes with the VLAN tags on the trunk.

I saved the switch and router configurations with `write memory`. The lab covers local routing and DHCP. It does not apply access-control lists between departments or test Internet connectivity.

[Back to the labs](README.md)
