# core/sniffer.py
import threading
import datetime
import re
from scapy.all import sniff, IP, DNS, DNSQR, Raw

APPROVED_EXTENSIONS = {
    "com","net","org","io","co","edu","gov","uk","us","ca","de","jp","fr","au"
}

DOMAIN_MAP = {
    "googlevideo": "YouTube (Video)",
    "youtube": "YouTube",
    "facebook": "Facebook",
    "instagram": "Instagram",
    "whatsapp": "WhatsApp",
    "netflix": "Netflix",
    "discord": "Discord",
    "github": "GitHub",
    "amazon": "Amazon",
    "microsoft": "Microsoft",
    "chatgpt": "ChatGPT"
}

class Sniffer:
    def __init__(self, storage, iface=None):
        self.storage = storage
        # إذا لم تحدد iface → استخدم wlan0
        self.iface = iface if iface else "wlan0"
        self.domain_pattern = re.compile(rb'(?:[a-z0-9-]{1,63}\.)+[a-z]{2,6}')

    def start(self):
        threading.Thread(target=self.sniff_thread, daemon=True).start()

    def sniff_thread(self):
        sniff(iface=self.iface, prn=self.packet_handler, store=0)

    def packet_handler(self, pkt):
        if not pkt.haslayer(IP):
            return

        domain = None
        if pkt.haslayer(DNS) and pkt.haslayer(DNSQR):
            try:
                domain = pkt[DNSQR].qname.decode()
            except:
                pass
        elif pkt.haslayer(Raw):
            matches = self.domain_pattern.findall(pkt[Raw].load.lower())
            if matches:
                domain = matches[0].decode(errors="ignore")

        if domain and self.is_clean_domain(domain):
            domain_readable = self.get_readable(domain)
            ts = datetime.datetime.now().strftime("%H:%M:%S")
            self.storage.add_packet(ts, pkt[IP].src, pkt[IP].dst, domain_readable)

    def is_clean_domain(self, d):
        try:
            d = d.lower().strip(".")
            return d.split(".")[-1] in APPROVED_EXTENSIONS
        except:
            return False

    def get_readable(self, domain):
        for k, v in DOMAIN_MAP.items():
            if k in domain:
                return v
        return domain
