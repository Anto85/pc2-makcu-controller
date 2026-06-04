import json
import signal
import sys
from shared_enums import WeaponID
import serial_makcu
import network_server
import mouse_worker

PATTERNS_FILE = "patterns.json"
MAKCU_PORT = "COM3"  # Modifier selon le port réel du Makcu

MEMORY_PATTERNS: dict = {}


def load_patterns() -> None:
    global MEMORY_PATTERNS
    with open(PATTERNS_FILE, "r") as f:
        raw_data = json.load(f)

    for name, pattern in raw_data.items():
        try:
            weapon_enum = WeaponID[name.upper()]
            MEMORY_PATTERNS[weapon_enum.value] = pattern
        except KeyError:
            print(f"Attention: Arme '{name}' introuvable dans l'Enum, ignorée.")

    print(f"Patterns chargés en RAM : {list(MEMORY_PATTERNS.keys())}")


def on_exit(sig, frame):
    print("\nArrêt propre...")
    serial_makcu.close()
    sys.exit(0)


def main() -> None:
    signal.signal(signal.SIGINT, on_exit)
    signal.signal(signal.SIGTERM, on_exit)

    load_patterns()
    serial_makcu.connect(MAKCU_PORT)
    network_server.start()
    mouse_worker.start(MEMORY_PATTERNS)

    print("PC2 Makcu Controller actif. Ctrl+C pour quitter.")
    signal.pause()


if __name__ == "__main__":
    main()
