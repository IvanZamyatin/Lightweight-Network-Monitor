from scapy.all import sniff, IP
from core.db import log_alert

def packet_callback(packet):
    if packet.haslayer(IP):
        ip_layer = packet.getlayer(IP)

        src = ip_layer.src
        dst = ip_layer.dst

        msg = f"Traffic: {src} -> {dst}"
        print(msg)

        # very simple heuristic
        if "192.168." not in src:
            alert = f"External source detected: {src}"
            print("[ALERT]", alert)
            log_alert("EXTERNAL_TRAFFIC", alert)


def start_sniffing():
    print("[+] Starting packet sniffer...")
    sniff(prn=packet_callback, store=0)