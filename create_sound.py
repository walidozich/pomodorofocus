
import wave
import struct
import math

# Sound characteristics
framerate = 44100  # Hz
duration = 0.5  # seconds
frequency = 880.0  # Hz (A5 note)
amplitude = 32767.0  # Max amplitude for 16-bit audio

# Generate samples
samples = []
for i in range(int(duration * framerate)):
    t = float(i) / framerate
    sample = amplitude * math.sin(2 * math.pi * frequency * t)
    samples.append(int(sample))

# Write to WAV file
with wave.open('notification.wav', 'w') as wav_file:
    wav_file.setnchannels(1)  # mono
    wav_file.setsampwidth(2)  # 16-bit
    wav_file.setframerate(framerate)
    for sample in samples:
        wav_file.writeframes(struct.pack('h', sample))

print("Generated notification.wav")
