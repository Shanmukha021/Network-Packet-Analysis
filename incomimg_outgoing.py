""" from scapy.all import rdpcap, IP

packets = rdpcap("capture.pcap")

# Replace with your IP
my_ip = "192.168.56.1"

incoming = 0
outgoing = 0

for packet in packets:

    if packet.haslayer(IP):

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        if src_ip == my_ip:
            outgoing += 1

        elif dst_ip == my_ip:
            incoming += 1

print("\nINCOMING PACKETS :", incoming)
print("OUTGOING PACKETS :", outgoing) """







from scapy.all import rdpcap, IP
import socket

packets = rdpcap("capture.pcap")

# Automatically get system IP
my_ip = socket.gethostbyname(socket.gethostname())

print("MY IP :", my_ip)

incoming = 0
outgoing = 0

for packet in packets:

    if packet.haslayer(IP):

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        if src_ip == my_ip:
            outgoing += 1

        elif dst_ip == my_ip:
            incoming += 1

print("\nINCOMING PACKETS :", incoming)
print("OUTGOING PACKETS :", outgoing)