import time
from threading import Thread

from core.db import init_db
from core.scanner import scan_network
from core.analyzer import detect_changes, simple_anomaly_check
from core.monitor import start_sniffing


def run_scanner():
    while True:
        devices = scan_network()
        detect_changes(devices)
        simple_anomaly_check(devices)
        time.sleep(15)


if __name__ == "__main__":
    init_db()

    print("""
    =========================
        NETWATCH IDS
    =========================
    """)

    # background network scanner
    scanner_thread = Thread(target=run_scanner, daemon=True)
    scanner_thread.start()

    # packet sniffer (main thread)
    start_sniffing()