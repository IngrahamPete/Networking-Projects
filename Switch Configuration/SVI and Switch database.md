# Reaching a Cisco 2960 switch through a management VLAN

I assigned a switch virtual interface (SVI) to VLAN 99 so the admin PC could reach the switch by IP. The admin PC received **four replies from 192.168.99.2**, with no packet loss in that test.

![Switch and three attached PCs](https://github.com/user-attachments/assets/75415ccd-ae56-4241-be63-cb7be2104828)

## Port and address plan

| Device | Switch port | VLAN | IPv4 address |
| --- | --- | ---: | --- |
| PC1 | Fa0/1 | 10 · Students | `192.168.10.10/24` |
| PC2 | Fa0/2 | 20 · Staff | `192.168.20.10/24` |
| Admin PC | Fa0/24 | 99 · Management | `192.168.99.10/24` |
| Switch | VLAN 99 SVI | 99 · Management | `192.168.99.2/24` |

The admin PC and SVI share a subnet. Their ping does not require a default gateway. Reaching that IP from a different subnet would require a routed path and a return path.

## Configuration

```text
enable
configure terminal
vlan 10
 name Students
vlan 20
 name Staff
vlan 99
 name Management
exit
interface fa0/1
 switchport mode access
 switchport access vlan 10
interface fa0/2
 switchport mode access
 switchport access vlan 20
interface fa0/24
 switchport mode access
 switchport access vlan 99
interface vlan 99
 ip address 192.168.99.2 255.255.255.0
 no shutdown
end
write memory
```

An SVI can be configured before a PC has an address. To bring its line protocol up on this switch, I need the VLAN to exist, the SVI to be enabled and an active port forwarding for that VLAN. An IP address on the attached PC alone cannot bring the SVI up.

## Verification

First, I used `show vlan brief` to check that the admin port was in VLAN 99.

![VLAN database and port membership](https://github.com/user-attachments/assets/8feacc94-bc1e-4fdd-b078-e28f57ff9c21)

Next, I checked the SVI address and interface state with `show ip interface brief`.

![Switch IP interface summary](https://github.com/user-attachments/assets/1400247b-bd16-479e-927c-d0621901d594)

Finally, I ran `ping 192.168.99.2` from the admin PC.

![Four replies from 192.168.99.2 with zero loss](https://github.com/user-attachments/assets/0b0c03fe-dd95-4d19-87fa-e9bc9c0f39fe)

This is **in-band management** because the admin PC uses the switch's regular network ports. A dedicated management VLAN separates that traffic logically. The ping verifies IP reachability, but it does not test SSH authentication or show that an SSH session was established.

[Back to the labs](../README.md)
