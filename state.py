from shared_enums import WeaponID

# Variables d'état partagées entre les threads (lecture/écriture atomique via GIL Python)
ACTIVE_WEAPON_ID: int = WeaponID.NONE
SLOT_1_WEAPON_ID: int = WeaponID.NONE
SLOT_2_WEAPON_ID: int = WeaponID.NONE
