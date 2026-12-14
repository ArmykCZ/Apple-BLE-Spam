# Apple-BLE-Spam
> **Status:** Work in Progress (Actively developing and refactoring)

## Overview
This is a personal educational project built in Python using the `Scapy` library to explore low-level Bluetooth Low Energy (BLE) communication. The primary goal is to understand how raw HCI (Host Controller Interface) commands work under the hood and how devices structure and broadcast BLE advertising packets (specifically focusing on proprietary Continuity payloads).

## Features
* Direct communication with the Bluetooth hardware adapter via raw HCI sockets.
* Dynamic generation of valid random BLE MAC addresses.
* Custom payload injection for testing BLE advertising packets.

## Prerequisites & Usage (Linux)
Because this script communicates directly with the Bluetooth controller at the hardware level, the interface must be detached from the OS Bluetooth daemon (`bluetoothd`) and run with root privileges:

```bash
# Install dependencies
pip install scapy

sudo hciconfig hci0 up

# Run the script
sudo python3 main.py
```
## Disclaimer
For Educational Purposes Only. This project was created strictly as a learning exercise to study wireless protocols and packet crafting. The author takes no responsibility for any misuse, damage, or legal consequences caused by the use of this code.

## Note & Project Conclusion

The main goal of this project was to explore how Bluetooth Low Energy (BLE) advertising works under the hood for Apple devices (the Continuity protocol), how these packets can be crafted and simulated via raw HCI commands, and to gain hands-on experience with low-level BLE communication in Python.

During the final stages of development, I ran into the real-world receiver-side limitations of how modern iOS devices handle incoming advertisements. To trigger an on-screen pop-up or action prompt, the signal strength (RSSI) must exceed a strict proximity threshold—which, in my testing environment, limited the effective range to a maximum of ~1.5 to 2 meters, alongside iOS rate-limiting mechanisms.

Because of these OS-level constraints, I am wrapping up this specific Apple BLE advertising repository here, as further code refactoring or readability improvements wouldn't change the underlying protocol limitations. 

To continue exploring Bluetooth security and packet analysis from the receiving end (passive scanning and decoding nearby device states), check out my follow-up BLE repository:
👉 **[BLE Passive Scanner & Analyzer](<https://github.com/ArmykCZ/BLE-Passive-Scanner>)**