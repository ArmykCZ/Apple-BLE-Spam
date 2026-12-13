import time
from random_ble import random_akce
import random
from scapy.all import RandMAC
from scapy.layers.bluetooth import (
    HCI_Command_Hdr,
    HCI_Hdr, HCI_Cmd_LE_Set_Advertising_Data, HCI_Cmd_LE_Set_Advertising_Parameters, HCI_Cmd_LE_Set_Random_Address,
    HCI_Cmd_Reset, HCI_Cmd_LE_Set_Advertise_Enable, BluetoothHCISocket
)

def mac():
    first = random.choice("cdef")
    second = random.choice("0123456789abcdef")
    r_m = RandMAC(f"{first}{second}:*:*:*:*:*")
    return str(r_m.upper())

def send_cmd(bt, cmd):
    ptk = HCI_Hdr() / HCI_Command_Hdr() / cmd
    bt.send(ptk)

def main():
    bt = BluetoothHCISocket(0)
    send_cmd(bt, HCI_Cmd_Reset())
    time.sleep(0.2)
    adv_params = HCI_Cmd_LE_Set_Advertising_Parameters(
        interval_min=0x00A0,
        interval_max=0x00A0,
        adv_type=0x03,
        own_addr_type=0x01
    )
    send_cmd(bt, adv_params)
    try:
        while True:
            r = mac()
            z = random_akce()
            send_cmd(bt, HCI_Cmd_LE_Set_Advertise_Enable(enable=0))
            send_cmd(bt, HCI_Cmd_LE_Set_Random_Address(address=r))
            send_cmd(bt, HCI_Cmd_LE_Set_Advertising_Data(len=len(z), data=z.ljust(31, b'\x00')))
            send_cmd(bt, HCI_Cmd_LE_Set_Advertise_Enable(enable=1))
            print(f"Advertising with MAC: {r}")
            time.sleep(3)
    except KeyboardInterrupt:
        send_cmd(bt, HCI_Cmd_LE_Set_Advertise_Enable(enable=0))
        print("Advertising stopped")

if __name__ == "__main__":
  main()