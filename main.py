# main.py
from tkinter import Tk
from core.storage import PacketStorage
from core.analyzer import Analyzer
from core.sniffer import Sniffer
from ui.app import AppUI

def main():
    storage = PacketStorage()
    analyzer = Analyzer(storage)

    # Sniffer يلتقط باكتات من wlan0 دائمًا
    sniffer = Sniffer(storage)  # iface=None → تلقائي wlan0
    sniffer.start()

    root = Tk()
    app = AppUI(root, storage, analyzer)
    root.mainloop()

if __name__ == "__main__":
    main()
