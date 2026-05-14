from scapy.all import rdpcap, IP
import socket

packets = rdpcap("capture.pcap")

visited_sites = {}

for packet in packets:

    if packet.haslayer(IP):

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        for ip in [src_ip, dst_ip]:

            if ip not in visited_sites:

                try:
                    domain = socket.gethostbyaddr(ip)[0]

                except:
                    domain = "Unknown"

                visited_sites[ip] = domain

print("\nIP ADDRESS  --->  DOMAIN NAME\n")

for ip, domain in visited_sites.items():
    print(ip, " ---> ", domain)