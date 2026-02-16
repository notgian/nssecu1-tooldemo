from scapy.all import IP, UDP, DNS, DNSQR, send
import time

def spoof_dns_packet():
    dns_server = "8.8.8.8"
    source_ip = "10.0.2.50"
    target_domain = "maliciousdomain.com"

    packet = (
        IP(src=source_ip, dst=dns_server) /
        UDP(sport=44556, dport=53) /
        DNS(rd=1, qd=DNSQR(qname=target_domain))
    )
    
    print("sending spoofed dns packet") 
    send(packet)


def spoof_packet():
    target_ip = "206.168.34.44"
    target_port = 4444
    source_ip = "10.0.2.38"

    packet = IP(src=source_ip, dst=target_ip) / UDP(sport=4444, dport=target_port) / "I am evil muahahahaha"
    print("sending packet with a spoofed suspicious ip address")
    send(packet)


if __name__ == "__main__":
    x = 0

    # A simple loop to periodically send the spoofed packets
    while(True):
        if (x % 5 == 0):
            spoof_dns_packet()
        else:
            spoof_packet()
        x += 1
        time.sleep(3)
