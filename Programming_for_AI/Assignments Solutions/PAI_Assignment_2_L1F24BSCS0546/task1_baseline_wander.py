import numpy as np
from scipy.signal import butter, filtfilt

record_path = "ptb-xl-a-large-publicly-available-electrocardiography-dataset-1.0.3/records500/00000/00001_hr.dat"
signal = np.fromfile(record_path, dtype=np.int16).reshape(-1, 12).astype(np.float32)
fs = 500  # 500 Hz

b, a = butter(N=4, Wn=0.5, btype="low", fs=fs)

reference_channel = np.mean(signal, axis=1)
baseline_wander = filtfilt(b, a, reference_channel)

cleaned_signal = signal - baseline_wander[:, np.newaxis]

print("Original signal shape:", signal.shape)
print("Cleaned signal shape:", cleaned_signal.shape)
print("Mean before BW correction (Lead I, II):", np.mean(signal[:, :2], axis=0))
print("Mean after BW correction  (Lead I, II):", np.mean(cleaned_signal[:, :2], axis=0))