import wave
import struct

OUTPUT_PATH = "intro.wav"
SAMPLE_RATE = 16000
DURATION_SECONDS = 21

with wave.open(OUTPUT_PATH, "w") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SAMPLE_RATE)
    samples = [0] * SAMPLE_RATE * DURATION_SECONDS
    wf.writeframes(struct.pack("<" + "h" * len(samples), *samples))

print("intro.wav generated.")