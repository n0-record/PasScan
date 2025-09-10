# Progress 

This project is a modular Python tool for **detecting, capturing, and analyzing Wi-Fi traffic**.

---

## ✅ Done

1. **Finding surrounding networks**  
   - Uses `nmcli` to list available SSID/BSSID pairs.
   - Handles escaped characters (`\:`) and formats them cleanly.

2. **Selecting a network and storing info in a config file**  
   - User selects SSID + BSSID.
   - Saves details into `config.ini`.

3. **Adapter detection and storage**  
   - Detects available wireless interfaces via `/sys/class/net/*/wireless`.
   - If multiple, prompts user to select one.
   - Stores adapter in `config.ini` for future use.

4. **Checking the connected network**  
   - Detects currently connected Wi-Fi.  
   - Compares it against the stored target BSSID.

5. **Packet capturing**  
   - If target network is connected → start capture via `tshark`.  
   - Saves packets into timestamped `.pcap` files.

---

## 🚧 Work in Progress

1. Extract and reconstruct **files, images, credentials** from captured traffic. 

2. Sort recovered files by type (images, documents, etc.).

---

## 🔮 Future Work

- On disconnection from target network:
  - Run extraction automatically on stored PCAPs.
  - Organize extracted data into separate folders/files.
- Implement **file rotation** for long-running captures.

---

## 💡 Maybe (Ideas)

- Add a **UI option to select the interface** instead of terminal-only input.
- Generate **reports**:
  - Which websites were visited.
  - Categorize domains into groups (social, shopping, etc.).
- Experiment with **HTTPS downgrade attacks** for deeper inspection:  
  [Downgrading HTTPS to HTTP – Bypassing HSTS in MITM attacks](https://www.linkedin.com/pulse/downgrading-https-http-bypassing-hsts-mitm-attacks-aditya-srivastava-l0elc/)

---

## 📂 Current Modules

- **`check_things.py`** → Network discovery, adapter detection, config management.  
- **`capture.py`** → Starts live packet capture on the target BSSID.  
- **`extract.py`** → Analyzes PCAP files using `tshark` (protocol hierarchy statistics).  
- **`main.py`** → Orchestrates workflow:
  - Setup config (if missing).
  - Detect target presence.
  - Start capture OR analyze last PCAP.

---
