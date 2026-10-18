# import os
# os.system("powershell -c \"[console]::beep(1000,500)\"")

# os.system("notepad")

import numpy as np
import wave

# Settings
sample_rate = 44100
duration = 0.1  # seconds per bit
freq_0 = 15000000000
freq_1 = 20000000000

message = "Hi Darth"

# Convert to binary
binary = ''.join(format(ord(c), '08b') for c in message)

audio = []

for bit in binary:
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    
    if bit == '0':
        tone = np.sin(2 * np.pi * freq_0 * t)
    else:
        tone = np.sin(2 * np.pi * freq_1 * t)
    
    audio.extend(tone)
    # print(audio)
# Normalize
audio = np.array(audio)
audio = (audio * 32767).astype(np.int16)

# Save WAV
with wave.open("output.wav", "w") as f:
    f.setnchannels(1)
    f.setsampwidth(2)
    f.setframerate(sample_rate)
    f.writeframes(audio.tobytes())

print("Audio created!")