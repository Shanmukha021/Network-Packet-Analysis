from scapy.all import rdpcap, IP
from collections import defaultdict
import socket

packets = rdpcap("capture.pcap")

my_ip = "10.230.25.68"

upload_data = defaultdict(int)
download_data = defaultdict(int)

packet_count = defaultdict(int)

domains = {}

for packet in packets:

    if packet.haslayer(IP):

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        size = len(packet)

        # OUTGOING
        if src_ip == my_ip:

            upload_data[dst_ip] += size
            packet_count[dst_ip] += 1

        # INCOMING
        elif dst_ip == my_ip:

            download_data[src_ip] += size
            packet_count[src_ip] += 1

# DNS Lookup
all_ips = set(list(upload_data.keys()) + list(download_data.keys()))

for ip in all_ips:

    try:
        domain = socket.gethostbyaddr(ip)[0]

    except:
        domain = "Unknown"

    domains[ip] = domain

# DISPLAY
print("\nWEBSITE TRAFFIC SUMMARY\n")

for ip in all_ips:

    print("DOMAIN :", domains[ip])
    print("IP :", ip)

    print("UPLOAD :", upload_data[ip], "bytes")
    print("DOWNLOAD :", download_data[ip], "bytes")

    print("PACKETS :", packet_count[ip])

    print("--------------------------------")