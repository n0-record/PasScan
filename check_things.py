import subprocess
import platform
import configparser

os_name = platform.system()
# os_name = 'HiddenTHing'
CONFIG_FILE = 'config.ini'
SECTION = 'WiFi'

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
                ssid = ssid.replace('\\:', ':')  # fixed escaped colons in SSID 
                bssid = bssid.replace('\\:', ':')  # fixed escaped colons in BSSID // without this the output will be '1E\:33\:F7\:92\:24\:G7'
                networks.append((ssid, bssid))

        except subprocess.CalledProcessError: #error catching I still have to better understand this
            print("Error fetching Wi-Fi networks.")
    else:
        print("Bro, you really need to switch to Linux. Once you get the hang of it, there's no going back.")
    return networks

def check_connected():
    if os_name == 'Linux':
        cmd = ['nmcli', '-t', '--get-values', 'IN-USE,SSID,BSSID', 'device', 'wifi', 'list']
        try:
            out = subprocess.check_output(cmd, text=True)
            for line in out.splitlines():
                parts = line.split(':', 2)
                ssid = parts[1].replace('\\:', ':') # fixed escaped colons in SSID 
                bssid = parts[2].replace('\\:', ':').upper()# fixed escaped colons in BSSID // without this the output will be '1E\:33\:F7\:92\:24\:G7'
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

def save_config(ssid, bssid):
    cfg = configparser.ConfigParser()
    cfg[SECTION] = {'ssid': ssid, 'bssid': bssid}
    with open(CONFIG_FILE, 'w') as f:
        cfg.write(f)
    print(f"Saved SSID/BSSID to {CONFIG_FILE}")