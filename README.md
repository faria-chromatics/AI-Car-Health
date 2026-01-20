Flow:
Phone Mic → Librosa → Features → Summary → Gemini → Health Insight → % Score


y, sr = librosa.load("data/car-sound-effect.mp3", sr=None)

1. y → The Audio Signal (Waveform)
y is a NumPy array containing the raw audio samples.

Think of it as:
“The actual sound, converted into numbers.”

Example:
print(type(y))      # <class 'numpy.ndarray'>
print(y.shape)     # (220500,)


Each value in y represents the amplitude of the sound at a specific moment in time.
Values are usually between -1.0 and 1.0
More samples = longer audio

If your sound is 5 seconds long at 44,100 Hz:
5 sec × 44,100 samples/sec = 220,500 values
So y looks like:
[ 0.0012, 0.0031, -0.0025, ... ]


2. sr → Sample Rate (How Fast the Sound Was Recorded)

sr is the sample rate in Hertz (Hz).

Example:
print(sr)  # 44100


This means:
The sound was recorded at 44,100 samples per second.
Common values:
44,100 Hz → CD quality
48,000 Hz → Professional audio
16,000 Hz → Voice recordings

Why sr=None Matters
If you use:
librosa.load(..., sr=None)
Librosa keeps the original sample rate.
If you use:
librosa.load(..., sr=22050)
Librosa will resample the audio to 22,050 Hz.
For engine sound analysis, keeping the original rate is usually better.


From y and sr, you can compute:
FFT - Dominant engine frequencies
RMS	- Vibration intensity
MFCC - Sound patterns
Spectrogram - Visual anomalies
Zero-crossing rate - Noise roughness





Output:

Loading audio file...
Audio file loaded.
Duration: 29.28 seconds
Average Frequency: 1275.80 Hz
Peak Frequency: 59.25 Hz
High-Frequency Spikes (>4000 Hz): 528563
Based on the data provided, here is the diagnostic assessment:

### 1. Engine Health: **POOR**

**Reasoning:** While the Peak Frequency (59.25 Hz) indicates a consistent fundamental rotation (likely the firing order at a standard RPM), the **High-Frequency Spikes count (528,563)** is alarmingly high for a 29-second clip.

A healthy engine sound profile is dominated by low-to-mid frequencies (combustion thrum). Frequencies above 4000 Hz represent hissing, screeching, or metal-on-metal grinding. Averaging roughly **18,000 high-frequency events per second** indicates a continuous, severe mechanical or pneumatic failure rather than an intermittent tick.

### 2. Possible Issues
Based on the high volume of >4000 Hz activity, the following issues are most likely:

*   **Vacuum or Intake Manifold Leak:** A constant, high-pitched "hissing" sound creates a dense amount of high-frequency data. This is often caused by a cracked hose, failed gasket, or PCV valve failure.
*   **Worn Accessory Bearings:** The water pump, alternator, or tensioner pulley bearings may be failing. When these grind, they produce a constant high-frequency metallic "shriek" or "growl."
*   **Belt Slippage:** A loose or glazed serpentine belt can create a continuous high-pitched squeal.
*   **Turbocharger Failure (if equipped):** The "dentist drill" sound of a failing turbocharger bearing lives almost exclusively in the high-frequency range.

### 3. Recommendation
**Do not drive the vehicle for long distances until inspected.**

1.  **Perform a "Smoke Test":** This is the fastest way to confirm or rule out a vacuum leak, which is the most likely culprit given the continuous high-frequency data.
2.  **Inspect Pulleys/Belts:** With the engine off, check the serpentine belt for glazing. If safe, use a mechanic's stethoscope (or a long screwdriver) against accessory components (Alternator/AC/Water Pump) while the engine runs to isolate the grinding bearing.
3.  **Check Oil Levels:** Ensure this is not upper-valvetrain starvation causing metal-on-metal friction.