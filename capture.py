import configparser
import subprocess
import datetime

def start_capture(config_file="config.ini"):
    config = configparser.ConfigParser()
    config.read(config_file)

    try:
        ssid = config["WiFi"]["SSID"]
        bssid = config["WiFi"]["BSSID"]
        adapter = config["Adapter"]["Adapter"]
    except KeyError as e:
        print(f"[-] Config file missing required field: {e}")
        return None, None, None, None

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    outfile = f"capture_{ssid.replace(' ', '_')}_{timestamp}.pcap"

    cmd = [
        "tshark",
        "-i", adapter,
        "-w", outfile,
        "-f", f"wlan host {bssid}"
    ]

    print(f"[+] Starting capture on adapter: {adapter}")
    print(f"[+] Target SSID: {ssid} | BSSID: {bssid}")
    print(f"[+] Saving packets to {outfile}")

    try:
        proc = subprocess.Popen(cmd)  # non-blocking
    except FileNotFoundError:
        print("[-] Tshark not found. Install Wireshark/Tshark first.")
        return None, None, None, None

    return proc, outfile, bssid, adapter
