
# Wi-Fi Packet Capture Tool (PasScan)

A modular Python tool for **detecting, capturing, and analyzing Wi-Fi traffic**.  
It automates network discovery, stores target details, captures packets with `tshark`, and extracts insights from stored `.pcap` files.

---

## ✨ Features

- **Network Discovery**
  - Lists surrounding Wi-Fi networks (SSID + BSSID).
  - Detects available adapters and saves configuration to `config.ini`.

- **Target Detection**
  - Compares the connected network against stored BSSID.
  - Starts packet capture only when connected to the target AP.

- **Packet Capture**
  - Runs `tshark` on the chosen adapter.
  - Saves captures into timestamped `.pcap` files.

- **PCAP Analysis**
  - Automatically analyzes the most recent capture when not connected to target.
  - Uses `tshark` to generate protocol hierarchy statistics.

- **Config Management**
  - Stores SSID, BSSID, and Adapter persistently in `config.ini`.
  - Reuse the config until it’s manually deleted.

---

## 📂 Project Structure

```md
.
├── check_things.py   # Network discovery, adapter detection, config handling
├── capture.py        # Starts live packet capture on target Wi-Fi
├── extract.py        # Analyzes stored PCAPs
├── main.py           # Orchestrates workflow
├── config.ini        # Auto-generated config file (ignored in Git)
├── Progress.md       # Project Progress
└── README.md         # Project documentation
```

---

## ⚡ Usage

1. **Install Dependencies**
   - Python 3.8+
   - `tshark` (part of Wireshark)
   - Linux OS (uses `nmcli` and `/sys/class/net`)

2. **Run the Script**

   ```bash
   python3 main.py
    ```

    - On first run → prompts you to select SSID, BSSID, and adapter.
    - Saves configuration to `config.ini`.

3. **Capture Workflow**

   - If connected to target network → starts live capture.
   - If not connected → analyzes the most recent `.pcap`.

---

## ⚠️ Disclaimer

This tool is intended for **educational and research purposes only**.
Do not use it on networks without **explicit authorization**. Unauthorized packet capture may be **illegal**.
