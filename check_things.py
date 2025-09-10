import subprocess
import platform
import configparser
import glob

os_name = platform.system()
CONFIG_FILE = 'config.ini'
SECTION = 'WiFi'
SECTION2 = 'Adapter'

def list_networks():
    networks = []
    if os_name == 'Linux':
        cmd = ['nmcli', '-t', '--get-values', 'SSID,BSSID', 'device', 'wifi', 'list']
        try:
            out = subprocess.check_output(cmd, text=True)
            for line in out.splitlines():
                if not line.strip():
                    continue
                ssid, bssid = line.split(':', 1)
                ssid = ssid.replace('\\:', ':')
                bssid = bssid.replace('\\:', ':').upper()
                networks.append((ssid, bssid))
        except subprocess.CalledProcessError:
            print("Error fetching Wi-Fi networks.")
    else:
        print("Bro, you really need to switch to Linux. Once you get the hang of it, there's no going back.")
    return networks

def check_connected(mode="bssid"):
    if os_name == 'Linux':
        cmd = ['nmcli', '-t', '--get-values', 'IN-USE,SSID,BSSID', 'device', 'wifi', 'list']
        try:
            out = subprocess.check_output(cmd, text=True)
            for line in out.splitlines():
                parts = line.split(':', 2)
                if len(parts) < 3:
                    continue
                in_use, ssid, bssid = parts
                ssid = ssid.replace('\\:', ':')
                bssid = bssid.replace('\\:', ':').upper()

                if in_use == "*":
                    if mode == "bssid":
                        return bssid
                    else:
                        return f"{ssid} ({bssid})"
        except subprocess.CalledProcessError:
            print("Error checking connected Wi-Fi.")
    return None

def select_wifi(networks):
    print("Available networks:")
    for idx, (ssid, bssid) in enumerate(networks, start=1):
        print(f"{idx}. {ssid} ({bssid})")
    while True:
        choice = input("Choose Wi-Fi by number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(networks):
            return networks[int(choice) - 1]
        print("Invalid choice. Try again.")

def find_adapter():
    wifi_ifaces = [path.split("/")[4] for path in glob.glob("/sys/class/net/*/wireless")]
    if not wifi_ifaces:
        print("No wireless interfaces found.")
        return None
    elif len(wifi_ifaces) == 1:
        return wifi_ifaces[0]
    else:
        print("Multiple wireless interfaces detected:")
        for i, iface in enumerate(wifi_ifaces, 1):
            print(f"{i}. {iface}")
        while True:
            try:
                choice = int(input("\nSelect interface (number): "))
                if 1 <= choice <= len(wifi_ifaces):
                    return wifi_ifaces[choice - 1]
                else:
                    print("Invalid selection, try again.")
            except ValueError:
                print("Please enter a valid number.")

def save_config(ssid, bssid, adapter):
    cfg = configparser.ConfigParser()
    cfg[SECTION] = {'SSID': ssid, 'BSSID': bssid}
    cfg[SECTION2] = {'Adapter': adapter}
    with open(CONFIG_FILE, 'w') as f:
        cfg.write(f)
    print(f"Saved SSID, BSSID, and Adapter to {CONFIG_FILE}")
