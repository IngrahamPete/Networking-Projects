# Extending two VLANs across two switches

I put PCs in VLANs 20 and 30 on two switches. The trunk carries both VLANs between switches. It does not route traffic from one VLAN to the other.

![Two-switch VLAN topology](https://github.com/user-attachments/assets/35da40ee-5628-4211-9c17-1d83a73409c0)

## Port map

| VLAN | SW0 | SW1 | Subnet |
| --- | --- | --- | --- |
| 20 | Fa0/1 · PC0 · `172.16.20.2` | Fa0/1 · PC1 · `172.16.20.3` | `172.16.20.0/24` |
| 30 | Fa0/2 · PC3 · `172.16.30.2` | Fa0/2 · PC4 · `172.16.30.3` | `172.16.30.0/24` |

## Configuration

I used the same access-port layout on both switches. The original lab explicitly set SW0's Gi0/1 to trunk mode. For a repeatable setup, the example below also sets the corresponding port on SW1 to trunk mode. Use the actual uplink on each switch if the cabling differs.

```text
enable
configure terminal
vlan 20
vlan 30
exit
interface fa0/1
 switchport mode access
 switchport access vlan 20
interface fa0/2
 switchport mode access
 switchport access vlan 30
interface gi0/1
 switchport mode trunk
end
show vlan brief
show interfaces trunk
```

A crossover cable provides a physical link. A switch port can negotiate trunking when its mode and peer allow it, but the cable itself does not select trunk mode.

## Checks to run

These are expected outcomes for the design. The topology image is not a packet trace.

| Path | Expected outcome | If the result differs |
| --- | --- | --- |
| PC0 to PC1 | Replies within VLAN 20 | Check Fa0/1 membership on both switches and VLAN 20 on the trunk. |
| PC3 to PC4 | Replies within VLAN 30 | Check Fa0/2 membership on both switches and VLAN 30 on the trunk. |
| PC0 to PC3 | No routed path in this Layer 2 lab | Check for a router or Layer 3 switch before expecting the VLANs to communicate. |

For the routed version, see the [four-VLAN campus design](../Network%20Design%20%26%20Implementation%20Project.md).

[Back to the labs](../README.md)
