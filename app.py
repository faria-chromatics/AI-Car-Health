import librosa
import numpy as np
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

# Load audio
print("Loading audio file...")
y, sr = librosa.load("data/car-sound-effect.mp3", sr=None)
print("Audio file loaded.")

# Duration

duration = librosa.get_duration(y=y, sr=sr)

# Frequency analysis
fft = np.abs(np.fft.rfft(y))
freqs = np.fft.rfftfreq(len(y), 1/sr)

avg_freq = np.sum(freqs * fft) / np.sum(fft)
peak_freq = freqs[np.argmax(fft)]

# High-frequency spikes (example threshold)
high_freq_spikes = np.sum(freqs > 4000)

# print(avg_freq, peak_freq, high_freq_spikes, duration)
print(f"Duration: {duration:.2f} seconds")
print(f"Average Frequency: {avg_freq:.2f} Hz")
print(f"Peak Frequency: {peak_freq:.2f} Hz")
print(f"High-Frequency Spikes (>4000 Hz): {high_freq_spikes}")

# Create client
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# for model in client.models.list():
#     print(model.name)

# Your engine sound summary
summary = f"""
You are an automotive diagnostics expert.

Based on the engine sound analysis below, determine:
1. Whether the engine health is GOOD, MODERATE, or POOR
2. The possible issues (if any)
3. A short recommendation

Engine sound analysis:
Duration: {duration:.2f} seconds
Average Frequency: {avg_freq:.2f} Hz
Peak Frequency: {peak_freq:.2f} Hz
High-Frequency Spikes (>4000 Hz): {high_freq_spikes}
"""


# Call Gemini
response = client.models.generate_content(
    model="gemini-3-pro-preview",
    contents=summary
)

# Print result
print(response.text)

