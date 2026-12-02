import wfdb
import numpy as np

record_path = "ptb-xl-a-large-publicly-available-electrocardiography-dataset-1.0.3/records500/00000/00001_hr"

# 1. Load using wfdb
signal_wfdb, meta = wfdb.rdsamp(record_path)
print("=== Using wfdb ===")
print("Shape:", signal_wfdb)
print("Leads:", meta["sig_name"])
print("First 5 samples (Lead I, II):\n", signal_wfdb[:5, :2])

# 2. Load raw .dat file using NumPy
signal_np = np.fromfile(record_path + ".dat", dtype=np.int16).reshape(-1, 12)
print("\n=== Using NumPy ===")
print("Shape:", signal_np.shape)
print("First 5 samples (Lead I, II):", signal_np[:5, :2])

