import random

def zarizeni():
    b = [
        b'\x14 ',  # AirPods Pro (2. generace)
        b'\x0e ',  # AirPods Pro (1. generace)
        b'\x02 ',  # AirPods (1. a 2. generace)
        b'\x13 ',  # AirPods (3. generace)
        b'\x0f ',  # AirPods Max
        b'\n ',  # AirPods Max (alternativní varianta / barva, \x0a)
        b'\x05 ',  # BeatsX
        b'\x06 ',  # Powerbeats3
        b'\x0b ',  # Powerbeats Pro
        b'\x10 ',  # Beats Flex
        b'\x11 ',  # Beats Studio Buds
        b'\x12 ',  # Beats Fit Pro
        b'\x03 ',  # Powerbeats
        b'\x09 ',  # Beats Studio3
        b'\x17 ',  # Beats Studio Pro
    ]
    zarizeni = random.choice(b)
    apple_zarizeni = (
            b'\x1e\xffL\x00\x07\x19\x07'
            + zarizeni
            + b'u\xaa0\x01\x00\x00E\x12\x12\x12\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
    )
    return apple_zarizeni

if __name__ == "__main__":
    zarizeni()