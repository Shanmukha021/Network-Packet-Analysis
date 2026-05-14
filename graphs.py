from scapy.all import rdpcap, IP
from collections import defaultdict
import matplotlib.pyplot as plt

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

# GRAPH
plt.figure(figsize=(8,5))

plt.bar(protocol_count.keys(), protocol_count.values())

plt.title("Protocol Wise Packet Count")

plt.xlabel("Protocols")
plt.ylabel("Packets")

plt.tight_layout()

plt.show()