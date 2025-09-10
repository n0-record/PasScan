import subprocess

def analyze_pcap(pcap_file):
    """Analyze pcap and print summary using tshark"""
    print(f"[+] Extracting packets from {pcap_file}")

    try:
        extract = subprocess.check_output(
            ["tshark", "-r", pcap_file, "-q", "-z", "io,phs"],
            text=True
        )
        print("=== Packet Summary ===")
        print(extract)
    except FileNotFoundError:
        print("[-] Tshark not found. Please install it.")
    except Exception as e:
        print(f"[-] Error analyzing capture: {e}")
