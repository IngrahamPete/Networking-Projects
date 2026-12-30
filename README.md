# Networking and server security labs

I built these labs to practice diagnosing connectivity and availability problems. The Cisco labs trace traffic from a switch port to a routed network. The NGINX lab looks at what happens when a server has to manage too many open connections.

## Featured projects

| Lab | What I worked on | Evidence |
| --- | --- | --- |
| [Campus network in Cisco Packet Tracer](Network%20Design%20%26%20Implementation%20Project.md) | Planned four subnets for 215 endpoints, configured 802.1Q routing and set up DHCP. | [Trunk status](Network%20Design%20%26%20Implementation%20Project.md#switch), [router interfaces and ping output](Network%20Design%20%26%20Implementation%20Project.md#verification) |
| [Ubuntu and Docker homelab](Ubuntu-Docker-Homelab.md) | Manage storage, container networking and remote access for more than ten services. | Architecture overview and a troubleshooting workflow, without live configuration files. |
| [NGINX connection management](DoS%20Mitigation%20Lab.md) | Compared connection limits and timeouts against a baseline in a controlled environment. | Monitoring and packet-capture observations, with the limits of the recorded evidence. |

## Switching and routing exercises

- [VLANs across two switches](Switch%20Configuration/Simple%20VLAN%20configuration.md): Why can two PCs on different switches communicate while two PCs on the same switch cannot?
- [Switch management with an SVI](Switch%20Configuration/SVI%20and%20Switch%20database.md): How can an administrator check a switch's management IP without a router?
- [Two routers and RIPv2](Router%20Configurations/Router%20Setup.md): What has to be in the routing table for traffic to get back to the sender?

## Check the address plan without Packet Tracer

Run [the offline address check](verify_plan.py) with Python 3.9 or later. It checks capacity after reserving the gateways, overlapping subnets and the remaining address space. It does not send traffic or log into any device.

```sh
python3 verify_plan.py
```

The four pools have room for **228 endpoints** after reserving one gateway per VLAN. The design calls for **215**, leaving **13 spare addresses** inside the pools. The unassigned `10.50.0.240/28` block is separate from those 13 addresses.
