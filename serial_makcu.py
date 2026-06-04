import serial

_ser: serial.Serial | None = None


def connect(port: str, baudrate: int = 115200) -> None:
    global _ser
    _ser = serial.Serial(port, baudrate, timeout=0)
    print(f"Makcu connecté sur {port} à {baudrate} bauds")


def move_mouse(dx: int, dy: int) -> None:
    if _ser is None:
        return
    # Protocole Makcu : commande move souris relative
    # Format : [0x01, dx_low, dx_high, dy_low, dy_high]
    dx_bytes = dx.to_bytes(2, byteorder="little", signed=True)
    dy_bytes = dy.to_bytes(2, byteorder="little", signed=True)
    _ser.write(b"\x01" + dx_bytes + dy_bytes)


def close() -> None:
    if _ser and _ser.is_open:
        _ser.close()
