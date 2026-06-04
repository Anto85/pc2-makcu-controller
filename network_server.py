import socket
import threading
from shared_enums import WeaponAction, WeaponID
import state

UDP_IP = "0.0.0.0"
UDP_PORT = 8000


def _listener_loop(sock: socket.socket) -> None:
    while True:
        data, _ = sock.recvfrom(16)
        if not data:
            continue

        action = data[0]

        if action == WeaponAction.INIT_WEAPONS and len(data) >= 3:
            state.SLOT_1_WEAPON_ID = data[1]
            state.SLOT_2_WEAPON_ID = data[2]
            print(f"Init: Slot1={data[1]}, Slot2={data[2]}")

        elif action == WeaponAction.SET_SLOT_1:
            state.ACTIVE_WEAPON_ID = state.SLOT_1_WEAPON_ID

        elif action == WeaponAction.SET_SLOT_2:
            state.ACTIVE_WEAPON_ID = state.SLOT_2_WEAPON_ID

        elif action == WeaponAction.HOLSTER:
            state.ACTIVE_WEAPON_ID = WeaponID.NONE


def start(ip: str = UDP_IP, port: int = UDP_PORT) -> None:
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((ip, port))
    print(f"Serveur UDP en écoute sur {ip}:{port}")

    t = threading.Thread(target=_listener_loop, args=(sock,), daemon=True)
    t.start()
