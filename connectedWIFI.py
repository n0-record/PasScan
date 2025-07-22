import subprocess,platform
os_Name = platform.system()
def Check_wifi():
    if os_Name == 'Linux':
        networks = "nmcli --fields IN-USE,BSSID device wifi list | grep '*'"
        output = subprocess.check_output(networks, shell=True, text=True)
        connected = output.replace('*', '').strip()
        return(connected)
        
    else:
        print("This is a sign to switch to linux. Here use this :- https://linuxmint.com ")
        
