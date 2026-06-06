from core.db import log_alert

previous_devices = set()

def detect_changes(devices):
    global previous_devices

    current = set((d["ip"], d["mac"]) for d in devices)

    new_devices = current - previous_devices
    gone_devices = previous_devices - current

    for ip, mac in new_devices:
        msg = f"New device detected: {ip} ({mac})"
        print("[ALERT]", msg)
        log_alert("NEW_DEVICE", msg)

    for ip, mac in gone_devices:
        msg = f"Device left network: {ip} ({mac})"
        print("[INFO]", msg)

    previous_devices = current


def simple_anomaly_check(devices):
    if len(devices) > 10:
        msg = "High number of devices on network"
        print("[WARNING]", msg)
        log_alert("ANOMALY", msg)