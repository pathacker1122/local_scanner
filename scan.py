#!/usr/bin/env python3

import argparse
import subprocess
import sys
from datetime import datetime
from scapy.all import ARP, Ether, srp
import ipaddress


def is_private_network(target):
    try:
        network = ipaddress.ip_network(target, strict=False)
        return network.is_private
    except ValueError:
        return False


def discover_hosts(network):
    arp = ARP(pdst=network)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = ether / arp

    result = srp(packet, timeout=3, verbose=False)[0]
    return [received.psrc for _, received in result]


def scan_host(ip, args):
    cmd = ["nmap"]

    if args.fast:
        cmd.append("-F")
    elif args.full:
        cmd.extend(["-p-", "-T4"])

    if args.service:
        cmd.append("-sV")

    if args.vuln:
        cmd.extend(["--script", "vuln"])

    cmd.append(ip)

    result = subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    print(result.stdout)
    return result.stdout


def save_prompt(output):
    choice = input("Save results to file? (y/n): ").strip().lower()
    if choice == "y":
        filename = f"scan_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, "w") as f:
            f.write(output)
        print(f"Saved as {filename}")


def main():
    parser = argparse.ArgumentParser(
        description="Network scanning utility",
        usage="sudo python3 scan.py <network> [options]"
    )

    parser.add_argument(
        "target",
        help="Target network (CIDR notation)"
    )

    parser.add_argument(
        "--fast",
        action="store_true",
        help="Scan common ports only"
    )

    parser.add_argument(
        "--full",
        action="store_true",
        help="Scan all ports"
    )

    parser.add_argument(
        "--service",
        action="store_true",
        help="Enable service detection"
    )

    parser.add_argument(
        "--vuln",
        action="store_true",
        help="Run vulnerability detection scripts"
    )

    args = parser.parse_args()

    if not is_private_network(args.target):
        print("Target must be a local network range.")
        sys.exit(1)

    print("Discovering hosts...\n")
    hosts = discover_hosts(args.target)

    if not hosts:
        print("No hosts found.")
        sys.exit(0)

    print("Hosts found:")
    for host in hosts:
        print(host)

    all_results = ""

    for host in hosts:
        print(f"\nScanning {host}...\n")
        result = scan_host(host, args)
        all_results += result + "\n"

    save_prompt(all_results)


if __name__ == "__main__":
    main()
