from check_things import list_networks, select_wifi, save_config, CONFIG_FILE, check_connected
import os

def main():
    print("Currently connected Wi-Fi:", check_connected())

    if not os.path.isfile(CONFIG_FILE):
        networks = list_networks()
        if not networks:
            print("No Wi-Fi networks found or unsupported OS.")
            return
        ssid, bssid = select_wifi(networks)
        save_config(ssid, bssid)
        print(f"Selected SSID: '{ssid}', BSSID: {bssid}")
    else:
        print(f"Configuration already exists in '{CONFIG_FILE}'.")

if __name__ == '__main__':
    main()