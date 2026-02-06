# core/storage.py
class PacketStorage:
    def __init__(self):
        self.packets = []
        self.domains = {}

    def add_packet(self, time, src, dst, domain):
        self.packets.append((time, src, dst, domain))
        if domain:
            self.domains[domain] = self.domains.get(domain, 0) + 1
