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
        print(f"Configuration already exists in '{CONFIG_FILE}'.\n If you want to change the Target device delete the file '{CONFIG_FILE}'")
        # if checkWifi == '3A:A2:21:66:3A:23': Here the static bssid will be replaced by the confg file and the check wifi will only include the bssid, right now check wifi is giving both ssid and bssid 
        # SSID has no requirments as it is only used so the user can find which wifi to connect to.

if __name__ == '__main__':
    main()