# core/analyzer.py
class Analyzer:
    def __init__(self, storage):
        self.storage = storage

    def top_domains(self, limit=5):
        sorted_domains = sorted(self.storage.domains.items(), key=lambda x: x[1], reverse=True)
        return sorted_domains[:limit]

    def most_active_domain(self):
        if not self.storage.domains:
            return None
        return max(self.storage.domains.items(), key=lambda x: x[1])[0]
