# Network Sentinel – Network Monitoring Tool

## Overview 

Network Sentinel is a real-time network monitoring tool written in Python with a Tkinter GUI.
It allows you to monitor:

1.Network packet traffic in real-time
2.Most active domains on your network
3.Which websites are most visited by connected devices
4.Export professional PDF reports with Top Domains and a Detection Summary

## Key Features
Live Packet Sniffing: Monitor IP, DNS, and Raw packets.

Domain Analysis: Converts popular domains into readable names (e.g., YouTube, Facebook).

Traffic Dashboard: Displays current traffic (packets/sec) and the most active domain.

PDF Reporting: Export a full report with logs, top domains, and a detection summary.

Filter Functionality: Search and filter logs in real-time.


# How It Works

When you run the program (python main.py):
A Storage object is created to store packets and domains.
A Sniffer thread starts capturing live network packets.
Each packet is analyzed to extract the domain (DNS or raw payload).
The GUI Dashboard updates in real-time with captured data.

The GUI shows:
Traffic → Packets per second (pkts/sec)
Active Session → Most active website currently
Most Active Domain → The domain visited the most
A table with all logged packets: timestamp, source IP, destination IP, and readable domain

PDF Export:
Press the 📄 Export PDF button to generate a detailed report in data/reports.
The report includes:
Detection Summary (most active domain)
Top 5 domains
Complete packet log table

## Requirements
- Python 3.14+
- Python libraries:

### Linux
sudo pacman -S python-scapy python-reportlab

## How to Run

python main.py

# Note: On Linux, sniffing requires elevated privileges:
sudo setcap cap_net_raw,cap_net_admin=eip $(which python3)

## Project Structure

network-monitor/
│
├── main.py
├── core/
│   ├── sniffer.py
│   ├── analyzer.py
│   ├── storage.py
├── ui/
│   ├── app.py
├── export/
│   ├── pdf_exporter.py
└── data/reports/

## Usage Instructions

1. Run the program: `python main.py`
2. Monitor the Dashboard:
   - Active Session → Currently most active website
   - Traffic → Packets/sec
   - Most Active → Most visited domain
3. Use Filter to search for any domain or IP.
4. Export PDF: Click "Export PDF" button. File saved in `data/reports/`.

## License

MIT License – Free to use and share with credit to the author.

