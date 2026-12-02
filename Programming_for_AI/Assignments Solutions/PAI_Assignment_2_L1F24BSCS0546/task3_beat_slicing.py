import os
import numpy as np
from scipy.signal import butter, filtfilt, find_peaks

# --- Task 1: Load & Remove Baseline Wander ---
record_path = "ptb-xl-a-large-publicly-available-electrocardiography-dataset-1.0.3/records500/00000/00001_hr.dat"
signal = np.fromfile(record_path, dtype=np.int16).reshape(-1, 12).astype(np.float32)
fs = 500
total_samples = signal.shape[0]

b_bw, a_bw = butter(N=4, Wn=0.5, btype="low", fs=fs)
baseline = filtfilt(b_bw, a_bw, np.mean(signal, axis=1))
cleaned_signal = signal - baseline[:, np.newaxis]

# --- Task 2: Pan-Tompkins R-Peak Detection on Lead-2 ---
lead2 = cleaned_signal[:, 1]
b_bp, a_bp = butter(N=4, Wn=[5, 15], btype="band", fs=fs)
bandpassed = filtfilt(b_bp, a_bp, lead2)
diff_signal = np.diff(bandpassed, prepend=bandpassed[0])
squared = diff_signal ** 2
window_size = int(0.15 * fs)
integrated = np.convolve(squared, np.ones(window_size) / window_size, mode="same")

threshold = np.mean(integrated) + 0.5 * np.std(integrated)
r_peaks, _ = find_peaks(integrated, height=threshold, distance=int(0.2 * fs))

# --- Task 3: Synchronized Beat Slicing & Storage ---
output_dir = "sample_beats"
os.makedirs(output_dir, exist_ok=True)

beat_counter = 1
for r in r_peaks:
    # Boundary check: ensure R >= 125 and R + 250 < total_samples
    if r >= 125 and r + 250 < total_samples:
        # Slice [R-125, R+250] inclusive -> 376 samples across all 12 leads
        beat = cleaned_signal[r - 125 : r + 251, :].T.astype(np.float32)  # shape: (12, 376)

        file_path = os.path.join(output_dir, f"beat{beat_counter}.npy")
        np.save(file_path, beat)
        print(f"Saved {file_path} | shape: {beat.shape} | dtype: {beat.dtype}")
        beat_counter += 1
    else:
        print(f"Skipped R-peak at {r} (too close to boundary)")

