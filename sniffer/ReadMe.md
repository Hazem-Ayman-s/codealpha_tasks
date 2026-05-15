# 🔍 Python Packet Sniffer

> A lightweight network packet sniffer built with **Scapy** that captures and analyzes live network traffic in real time.

---

## 📋 Features

- 📡 Captures live network packets using Scapy
- 🌐 Displays source and destination **IP addresses**
- 🔀 Identifies the transport protocol (**TCP / UDP**)
- 🔢 Extracts **source and destination ports**
- 📦 Shows **raw payload** data
- ⚙️ Captures a configurable number of packets (default: 20)

---

## ⚙️ Requirements

- Python 3.x
- [Scapy](https://scapy.net/)

Install dependencies:

```bash
pip install scapy
```

---

## 🚀 Usage

> ⚠️ **Root/Administrator privileges are required** for raw socket access.

**Linux / macOS:**
```bash
sudo python3 sniffer.py
```

**Windows** *(run terminal as Administrator)*:
```bash
python sniffer.py
```

---

## 📤 Example Output

```
Start Sniffing......
===================

[+] packet captured
Source IP: 192.168.1.10
Destination IP: 142.250.185.78
protocol: 6
Source Port: 54321, Destination Port: 443
Payload: b'\x17\x03\x03...'

===================
```

---

## 🛠️ Configuration

Modify the `count` parameter to control how many packets are captured:

```python
# Capture 20 packets (default)
sniff(prn=Analyze_packet, count=20)

# Capture unlimited packets
sniff(prn=Analyze_packet)

# Filter by interface and protocol
sniff(prn=Analyze_packet, count=20, iface="eth0", filter="tcp")
```

---

## 📁 Project Structure

```
📦 python-packet-sniffer
 ┗ 📜 sniffer.py       # Main packet sniffer script
 ┗ 📜 README.md        # Project documentation
```

---

## ⚠️ Disclaimer

This tool is intended for **educational purposes and authorized network analysis only**.  
Do **not** use it to capture traffic on networks you do not own or have explicit permission to monitor.  
Unauthorized packet sniffing may be **illegal** in your jurisdiction.

---

## 📄 License

This project is open source.

---

