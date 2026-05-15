from scapy.all import sniff,IP,TCP,UDP
def Analyze_packet(packet):
	print("===================")
	if packet.haslayer(IP):
		ip_src = packet[IP].src
		ip_dst = packet[IP].dst
		ip_proto = packet[IP].ip_proto
		print(f"\n[+] packet captured")
		print(f"Source IP: {ip_src}")
		print(f"Destination IP: {ip_dst}")
		print(f"protocol: {ip_proto}")

		if packet.haslayer(TCP):
			sPort = packet[TCP].sport
			dPort = packet[TCP].dport
			payload = bytes(packet[TCP].paylaod)
			print(f"Source Port: {sPort}, Destination Port: {dPort}")
			print(f"Payload: {payload}")

		elif packet.haslayer(UDP):
			sPort = packet[UDP].sport
			dPort = packet[UDP].dport
			payload = bytes(packet[UDP].paylaod)
			print(f"Source Port: {sPort}, Destination Port: {dPort}")
			print(f"Payload: {payload}")
	print("===================")



print("Start Sniffing......")
sniff(prn=Analyze_packet, count = 20)
