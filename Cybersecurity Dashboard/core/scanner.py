from scapy.all import ARP, Ether, srp
from core.db import log_device

def scan_network(ip_range="192.168.1.0/24"):
    print(f"[+] Scanning network: {ip_range}")

    arp = ARP(pdst=ip_range)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")

    packet = ether / arp
    result = srp(packet, timeout=2, verbose=0)[0]

    devices = []

    for sent, received in result:
        ip = received.psrc
        mac = received.hwsrc

        device = {
            "ip": ip,
            "mac": mac
        }

        log_device(ip, mac)
        devices.append(device)

    return devices