import check_things as ct
import os
import configparser
import capture
import extract

def set_config():
    print("Currently connected Wi-Fi:", ct.check_connected(mode="both"))

    if not os.path.isfile(ct.CONFIG_FILE):
        networks = ct.list_networks()
        if not networks:
            print("No Wi-Fi networks found or unsupported OS.")
            return
        ssid, bssid = ct.select_wifi(networks)
        adapter = ct.find_adapter()
        ct.save_config(ssid, bssid, adapter)
        print(f"Selected SSID: '{ssid}', BSSID: {bssid}")
    else:
        print(f"Configuration already exists in '{ct.CONFIG_FILE}'.\n"
              f"If you want to change the Target device, delete '{ct.CONFIG_FILE}'")

def main():
    set_config()
    config = configparser.ConfigParser()
    config.read(ct.CONFIG_FILE)

    bssid = config["WiFi"]["BSSID"]
    adapter = config["Adapter"]["Adapter"]

    if ct.check_connected() == bssid:
        print("Target Detected → Starting packet capture")
        proc, outfile, bssid, adapter = capture.start_capture()
        if proc:
            print("[+] Capture started. Press Ctrl+C to stop.")
    else:
        print("Target not detected → Running extraction")
        # extract recent pcap file
        import glob
        pcaps = sorted(glob.glob("capture_*.pcap"))
        if pcaps:
            extract.analyze_pcap(pcaps[-1])
        else:
            print("[-] No pcap files found for extraction.")

if __name__ == '__main__':
    main()
