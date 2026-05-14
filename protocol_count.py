from scapy.all import rdpcap, IP
from collections import defaultdict

packets = rdpcap("capture.pcap")

protocol_count = defaultdict(int)

for packet in packets:

    if packet.haslayer(IP):

        proto = packet[IP].proto

        if proto == 6:
            protocol = "TCP"

        elif proto == 17:
            protocol = "UDP"

        elif proto == 1:
            protocol = "ICMP"

        else:
            protocol = "OTHER"

        protocol_count[protocol] += 1

print("\nPROTOCOL WISE PACKET COUNT\n")

for proto, count in protocol_count.items():
    print(proto, ":", count)