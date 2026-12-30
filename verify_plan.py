"""Check the documented Packet Tracer IPv4 plan. No network access required."""

from ipaddress import IPv4Address, IPv4Network
from pathlib import Path
import sys

REPORT = Path(__file__).with_name("Network Design & Implementation Project.md")
BASE = IPv4Network("10.50.0.0/16")
NAMES = {10: "Students", 20: "Staff", 30: "Admin", 40: "Servers"}


def check_plan(report):
    """Validate the Markdown table against the router and DHCP examples."""
    rows = [line.strip().strip("|").split("|") for line in report.splitlines()
            if line.strip().startswith("|") and line.strip().split("|")[1].strip().isdigit()]
    commands = {line.strip() for line in report.splitlines()}
    networks = {}
    total = capacity = 0
    for row in rows:
        tag, name, count, subnet, gateway, leases, spare = (
            field.strip().strip("`") for field in row
        )
        vlan, required = int(tag), int(count)
        net, gw = IPv4Network(subnet), IPv4Address(gateway)
        if vlan in networks or NAMES.get(vlan) != name:
            raise ValueError(f"Unexpected or repeated VLAN: {tag} ({name})")
        if net.prefixlen > 30 or not net.subnet_of(BASE) or gw != net.network_address + 1:
            raise ValueError(f"Check subnet or first usable gateway for {name}")
        if any(net.overlaps(previous) for previous in networks.values()):
            raise ValueError(f"{name} overlaps another subnet")
        space = net.num_addresses - 3  # network, broadcast, gateway
        if required <= 0 or required > space or space - required != int(spare):
            raise ValueError(f"Incorrect capacity for {name}")
        first = int(gw + 1) % 256
        last = int(net.broadcast_address - 1) % 256
        expected_range = f".{first}–.{last}"
        if net.prefixlen < 24 or leases != expected_range:
            raise ValueError(f"Check lease range for {name}")
        expected = {
            f"ip address {gw} {net.netmask}", f"ip dhcp excluded-address {gw}",
            f"network {net.network_address} {net.netmask}", f"default-router {gw}",
            f"encapsulation dot1Q {tag}", f"ip dhcp pool {name.upper()}",
        }
        if not expected.issubset(commands):
            raise ValueError(f"Missing configuration lines for {name}: {sorted(expected - commands)}")
        networks[vlan] = net
        total += required
        capacity += space
    if set(networks) != set(NAMES):
        raise ValueError("Expected one row each for VLANs 10, 20, 30 and 40")
    return networks, total, capacity


if __name__ == "__main__":
    try:
        nets, needed, available = check_plan(REPORT.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        sys.exit(f"FAIL: {error}")
    for vlan, network in sorted(nets.items()):
        print(f"VLAN {vlan}  {NAMES[vlan]:<9} {network}  {network.num_addresses - 3} leases")
    print(f"PASS: {needed} planned endpoints, {available} leases, {available - needed} spare")
    print("Static plan only. No live DHCP, ping or routing tests were run.")
