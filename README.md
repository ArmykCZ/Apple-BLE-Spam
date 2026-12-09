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

# Run the script
sudo python3 main.py
```
## Disclaimer
For Educational Purposes Only. This project was created strictly as a learning exercise to study wireless protocols and packet crafting. The author takes no responsibility for any misuse, damage, or legal consequences caused by the use of this code.