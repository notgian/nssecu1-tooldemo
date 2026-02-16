from scapy.all import IP, UDP, DNS, DNSQR, send
import time

def spoof_dns_packet():
    dns_server = "8.8.8.8"
    spoofed_ip = "192.168.1.50"
    target_domain = "maliciousdomain.com"

    packet = (
        IP(src=spoofed_ip, dst=dns_server) /
        UDP(sport=44556, dport=53) /
        DNS(rd=1, qd=DNSQR(qname=target_domain))
    )
    
    print("sending spoofed dns packet") 
    send(packet)

def spoof_packet():
    target_ip = "204.8.231.129"
    target_port = 4444
    spoofed_ip = "50.125.206.15"

    packet = IP(src=spoofed_ip, dst=target_ip) / UDP(sport=4444, dport=target_port) / "I am evil muahahahaha"
    print("sending packet with a spoofed suspicious ip address")
    send(packet)

if __name__ == "__main__":
    x = 0
    while(True):
        if (x % 10 == 0):
            spoof_dns_packet()
        else:
            spoof_packet()
        x += 1
        time.sleep(3)
