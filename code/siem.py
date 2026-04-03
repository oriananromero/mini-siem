from scapy.all import sniff, IP, TCP
from collections import defaultdict
import time

#Dictionary to count connections from IP
connection_count = defaultdict(int)

# save start time
start_time = time.time()

#every packet calls this function
def packet_callback(packet):
    global start_time #allows to modify the var inside the function
    
    #filter for packets with IP layer
    if packet.haslayer(TCP):
        #filters only for SYN
        if packet[TCP].flags == "S":
            src_ip = packet[IP].src #extract origin IP
            connection_count[src_ip] += 1

    #check every 10 seconds
    if time.time() - start_time > 10:
        print("\n---ANALYSIS---")
        for ip, count in connection_count.items():
            if count > 10:
                print(f"[ALERT] Possible scan from {ip} ({count} connections)")
            else:
                print(f"{ip}: {count} connections")
        
        #Reset to avoid infinite accumulation
        connection_count.clear()
        start_time = time.time()

print("Analazing traffic...")
sniff(prn=packet_callback)
