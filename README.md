# NSSECU1 Tool Demo Files
This repository can be used to host files for our nssecu1 tool demo. 


## Wireshark Packet Spoofing
Using a simple python script, we will spoof packets that can be picked up by Wireshark.

### Usage
Run the python script. From the repo's root directory:

```
# requires scapy, which should already be on kali
# if you don't have scapy, run   pip install scapy
sudo python3 ./wireshark-spoof/spoof.py

```

### Directions:
1. Run the script in the background
2. Run Wireshark and start capturing on the interface eth0. If it cannot be found, selecting any will suffice.
3. Look for a DNS query made to maliciousdomain.com
4. Look for a request made to the IP **206.168.34.44** check this address on [https://www.abuseipdb.com/](https://www.abuseipdb.com/)
