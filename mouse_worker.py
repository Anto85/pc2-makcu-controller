import time
import threading
import ctypes
from shared_enums import WeaponID
import state
import serial_makcu

# Bouton gauche de la souris
VK_LBUTTON = 0x01


def _is_left_button_held() -> bool:
    return bool(ctypes.windll.user32.GetAsyncKeyState(VK_LBUTTON) & 0x8000)


def _apply_pattern(pattern: list) -> None:
    for step in pattern:
        if not _is_left_button_held() or state.ACTIVE_WEAPON_ID == WeaponID.NONE:
            break
        serial_makcu.move_mouse(step["dx"], step["dy"])
        time.sleep(step["delay_ms"] / 1000.0)


def _worker_loop(memory_patterns: dict) -> None:
    firing = False

    while True:
        weapon_id = state.ACTIVE_WEAPON_ID

        if weapon_id == WeaponID.NONE or weapon_id not in memory_patterns:
            firing = False
            time.sleep(0.001)
            continue

        if _is_left_button_held():
            if not firing:
                firing = True

            pattern = memory_patterns[weapon_id]
            _apply_pattern(pattern)
        else:
            firing = False
            time.sleep(0.001)


def start(memory_patterns: dict) -> None:
    t = threading.Thread(target=_worker_loop, args=(memory_patterns,), daemon=True)
    t.start()
    print("Mouse worker démarré.")
