import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
samples_sec = 50
duration = 60
time_axis = np.linspace(0, duration, samples_sec* duration) 

bpm_true = 72
frequency = bpm_true / 60.0
pulse = np.sin(2 * np.pi * frequency * time_axis)
pulse = np.clip(pulse, 0, None) ** 4 # flattens negatgive side 
noise = np.random.normal(0, 0.08, len(time_axis)) # creats the sharp peaks instead of smooth sin curve 
signal = pulse + noise

threshold = 0.5
min_gap = int(0.4 * samples_sec) # sets a 0.4 sec cooldown so a beat isnt double counted 
peaks = []
last_peak = -min_gap

for i in range(1, len(signal) - 1):
    if signal[i] > threshold and signal[i] > signal[i - 1] and signal[i] > signal[i + 1]:
        if i - last_peak >= min_gap:
            peaks.append(i)
            last_peak = i

peaks = np.array(peaks)

test_peaks = 12
test_bpm = test_peaks * 6
print(f"Test check (12 peaks in 10s): {test_bpm} BPM")

window_size = 10
for start in range(0, duration, window_size):
    end = start + window_size
    start_idx = start * samples_sec
    end_idx = end * samples_sec

    count = 0
    for p in peaks:
        if start_idx <= p < end_idx:
            count += 1

    bpm = count * 6

    if bpm < 50 or bpm > 120:
         print(f"ALERT: Outside 50-120 BPM")
    else:
        print(f"Window {start}-{end}s: {bpm} BPM")

plt.figure(figsize=(10, 4))
plt.plot(time_axis, signal, label="Pulse signal", color="steelblue")
plt.plot(time_axis[peaks], signal[peaks], "ro", label="Detected peaks")
plt.axhline(threshold, color="gray", linestyle="--", label="Threshold")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title("Heartbeat Detection (60s)")
plt.legend()
plt.tight_layout()
plt.savefig("heartbeat_plot.png")