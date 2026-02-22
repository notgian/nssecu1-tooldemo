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


### Demo
This subsection will elaborate on how the demo will go for wireshark in terms of in what order I (Gian) will say things and what I will point out.

1. Open up Wireshark. Gian will explain what this front page is w/ the interfaces.
2. Select the interface eth0 (Gian will mention it and when to do so)
3. Wait until a packet shows up and click on at least the first one. Gian will go over what information you can find in this packet.
    - Source and destination addresses
    - Protocol
    - Length
    - Data
        - Different network layer specific information
        - Hex dump on the bottom right
3a. If no packets appear, Just open the browser and/or open a new tab. It should give us some packets to view.
4. Restart the packet capture once mentioned, and then Gian will mention the filter. Type the filter `dns`
5. Open up a browser type 'github.com' (NOTE: cannot be reloading a page due to browser caching... I think)
6. Switch back to wireshark and see the github DNS queries. Do not end the packet capture.
8. Gian will mention the script. Start it in the background and switch back to wireshark. When prompted, enter the filter `dns.qry.name=='maliciousdomain.com'`. Note that this is only an example and a hypothetical domain.
9. Gian will mention something about suspicious or unknown IPs. Look for an packet with a destination IP address **206.168.34.44**. Copy the IP address with the [https://www.abuseipdb.com/](https://www.abuseipdb.com/)** (May choose to drop the website thing if need be for time)

### Demo TL;DR and Overview
- Show the Wiresharks ui and the (network) interaces
- Show what a captured packet looks like
- Show the feature of packet filters using the filter `dns` and by opening github.com in a browser
- Use the script and show how to filter by the dns.qry.name to find a query to an unwanted website 
- Use the script to show how we can find unwanted or unknown IPs
