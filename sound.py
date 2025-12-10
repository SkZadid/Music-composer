import serial
import time
import pygame

# === 1. Setup Serial ===
ser = serial.Serial('COM3', 9600, timeout=1)
time.sleep(2)

# === 2. Setup pygame ===
pygame.mixer.init()

# === 3. Define 4 themes ===
themes = {
    "theme1": {
        "drum": "sounds/theme1/drum1.wav",
        "guitar": "sounds/theme1/guitar1.wav",
        "fx": "sounds/theme1/fx1.wav",
        "piano": "sounds/theme1/piano1.wav",
        "multipad": "sounds/theme1/multipad1.wav",
        "flute": "sounds/theme1/flute1.wav",
    },
    "theme2": {
        "drum": "sounds/theme2/drum2.wav",
        "guitar": "sounds/theme2/guitar2.wav",
        "fx": "sounds/theme2/fx2.wav",
        "piano": "sounds/theme2/piano2.wav",
        "multipad": "sounds/theme2/multipad2.wav",
        "flute": "sounds/theme2/flute2.wav",
    },
    "theme3": {
        "drum": "sounds/theme3/drum3.wav",
        "guitar": "sounds/theme3/guitar3.wav",
        "fx": "sounds/theme3/fx3.wav",
        "piano": "sounds/theme3/piano3.wav",
        "multipad": "sounds/theme3/multipad3.wav",
        "flute": "sounds/theme3/flute3.wav",
    },
    "theme4": {
        "drum": "sounds/theme4/drum4.wav",
        "guitar": "sounds/theme4/guitar4.wav",
        "fx": "sounds/theme4/fx4.wav",
        "piano": "sounds/theme4/piano4.wav",
        "multipad": "sounds/theme4/multipad4.wav",
        "flute": "sounds/theme4/flute4.wav",
    }
}

# === 4. Map UID to card names ===
uid_to_card = {
    "336D195": "drum",
    "83FBF827": "guitar",
    "C38E155": "fx",
    "13E91E5": "piano",
    "23BD185": "multipad",
    "1317195": "flute",
    "A3D95814": "CARD7"  # Theme switcher
}

# === 5. Preload all sounds ===
loaded_sounds = {}
for theme_name, theme_sounds in themes.items():
    loaded_sounds[theme_name] = {}
    for card, path in theme_sounds.items():
        loaded_sounds[theme_name][card] = pygame.mixer.Sound(path)

# === 6. Track currently playing sounds ===
# Key format: (theme, card)
playing_sounds = {}

# === 7. Themes list and starting theme ===
theme_order = ["theme1", "theme2", "theme3", "theme4"]
theme_index = 0
current_theme = theme_order[theme_index]

print("✅ RFID music system ready! Place a card...")

# === 8. Main Loop ===
while True:
    if ser.in_waiting > 0:
        line = ser.readline().decode('utf-8').strip()

        if line.startswith("UID:"):
            uid = line[4:].replace(" ", "").upper()

            if uid not in uid_to_card:
                print("⚠️ Unknown UID:", uid)
                continue

            card = uid_to_card[uid]

            # === Theme switcher (CARD7) ===
            if card == "CARD7":
                theme_index = (theme_index + 1) % len(theme_order)
                current_theme = theme_order[theme_index]
                print(f"🎵 Theme switched! Now controlling: {current_theme}")
                continue

            # === Play / Stop sound for this card in current theme ===
            key = (current_theme, card)
            sound = loaded_sounds[current_theme][card]

            if playing_sounds.get(key, False):
                sound.stop()
                playing_sounds[key] = False
                print(f"🛑 Stopped: {card} in {current_theme}")
            else:
                sound.play(loops=-1)
                playing_sounds[key] = True
                print(f"🔊 Playing: {card} in {current_theme}")
