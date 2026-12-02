import numpy as np
from scipy.signal import butter, filtfilt, find_peaks

# --- Task 1: Load & Remove Baseline Wander ---
record_path = "ptb-xl-a-large-publicly-available-electrocardiography-dataset-1.0.3/records500/00000/00001_hr.dat"
signal = np.fromfile(record_path, dtype=np.int16).reshape(-1, 12).astype(np.float32)
fs = 500

b_bw, a_bw = butter(N=4, Wn=0.5, btype="low", fs=fs)
baseline = filtfilt(b_bw, a_bw, np.mean(signal, axis=1))
cleaned_signal = signal - baseline[:, np.newaxis]

# --- Task 2: Pan-Tompkins R-Peak Detection on Lead-2 (index 1) ---
lead2 = cleaned_signal[:, 1]

# a. Bandpass Filtering (5-15 Hz) to isolate QRS complex
b_bp, a_bp = butter(N=4, Wn=[5, 15], btype="band", fs=fs)
bandpassed = filtfilt(b_bp, a_bp, lead2)

# b. Differentiation (highlight steep R-wave slopes)
diff_signal = np.diff(bandpassed, prepend=bandpassed[0])

# c. Squaring (make all values positive & emphasize R-peaks)
squared = diff_signal ** 2

# d. Moving Window Integration (150 ms = 75 samples at 500 Hz)
window_size = int(0.15 * fs)  # 75 samples
integrated = np.convolve(squared, np.ones(window_size) / window_size, mode="same")

# e. Dynamic Thresholding to find R-peak indices
threshold = np.mean(integrated) + 0.5 * np.std(integrated)
min_distance = int(0.2 * fs)  # 200 ms refractory period between heartbeats
r_peaks, _ = find_peaks(integrated, height=threshold, distance=min_distance)

print("Detected R-peak indices:", r_peaks)
print("Total heartbeats detected:", len(r_peaks))

