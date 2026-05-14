from scapy.all import rdpcap, IP

# Load packets
packets = rdpcap("capture.pcap")

print("TOTAL PACKETS :", len(packets))

print("\nSOURCE IP  --->  DESTINATION IP\n")

for packet in packets:

    if packet.haslayer(IP):

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        print(src_ip, " ---> ", dst_ip)