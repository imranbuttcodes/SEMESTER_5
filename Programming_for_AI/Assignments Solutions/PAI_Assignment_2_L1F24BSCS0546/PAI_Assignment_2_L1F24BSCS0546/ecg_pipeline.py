import os
import csv
import ast
import numpy as np
from scipy.signal import butter, filtfilt, find_peaks

DATASET_DIR = "ptb-xl-a-large-publicly-available-electrocardiography-dataset-1.0.3"
SCP_CSV = os.path.join(DATASET_DIR, "scp_statements.csv")
DB_CSV = os.path.join(DATASET_DIR, "ptbxl_database.csv")
OUTPUT_BEATS_DIR = "beats"
MASTER_CSV = "master_beats_index.csv"
FS = 500
MAX_RECORDS = None  # just for testing we can set small value like 2 for quick testing

b_bw, a_bw = butter(4, 0.5, btype="low", fs=FS)
b_bp, a_bp = butter(4, [5, 15], btype="band", fs=FS)


# Task 4: Load SCP codes for MI and NORM
def load_scp_mapping(scp_csv_path):
    scp_to_class = {}
    with open(scp_csv_path, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            code = row[""].strip()  # First column is the SCP code
            diag_class = row["diagnostic_class"].strip()
            if diag_class in ("MI", "NORM"):
                scp_to_class[code] = diag_class
    return scp_to_class


def get_record_label(scp_codes_str, scp_to_class):
    codes = ast.literal_eval(scp_codes_str)
    labels = {scp_to_class[c] for c in codes if c in scp_to_class}
    if "MI" in labels:
        return "MI"
    if "NORM" in labels:
        return "NORM"
    return None


# Task 1: Baseline wander removal
def remove_baseline_wander(signal):
    # Estimate < 0.5 Hz drift from channel average and subtract via broadcasting
    baseline = filtfilt(b_bw, a_bw, np.mean(signal, axis=1))
    return signal - baseline[:, np.newaxis]


# Task 2: Pan-Tompkins R-peak detection on Lead-2
def detect_r_peaks(cleaned_signal, fs=FS):
    lead2 = cleaned_signal[:, 1]
    bandpassed = filtfilt(b_bp, a_bp, lead2)
    squared = np.diff(bandpassed, prepend=bandpassed[0]) ** 2
    win = int(0.15 * fs)
    integrated = np.convolve(squared, np.ones(win) / win, mode="same")
    thresh = np.mean(integrated) + 0.5 * np.std(integrated)
    r_peaks, _ = find_peaks(integrated, height=thresh, distance=int(0.2 * fs))
    return r_peaks


def main():
    os.makedirs(OUTPUT_BEATS_DIR, exist_ok=True)
    scp_to_class = load_scp_mapping(SCP_CSV)
    beat_counter = 1
    records_done = 0

    with open(DB_CSV, "r", encoding="utf-8") as db_f, \
         open(MASTER_CSV, "w", newline="", encoding="utf-8") as out_f:

        writer = csv.writer(out_f)
        writer.writerow(["patient_id", "file_name", "label"])

        csv_reader = csv.DictReader(db_f) 
        for row in csv_reader:
            label = get_record_label(row["scp_codes"], scp_to_class)
            if label is None:
                continue

            dat_path = os.path.join(DATASET_DIR, row["filename_hr"] + ".dat")
            if not os.path.exists(dat_path):
                continue

            signal = np.fromfile(dat_path, dtype=np.int16).reshape(-1, 12).astype(np.float32)
            cleaned = remove_baseline_wander(signal)
            r_peaks = detect_r_peaks(cleaned)

            total_samples = cleaned.shape[0]
            patient_id = row["patient_id"]

            # Task 3 & 4: Slice beats and log to CSV
            for r in r_peaks:
                if r >= 125 and r + 250 < total_samples:
                    beat = cleaned[r - 125 : r + 251, :].T.astype(np.float32)
                    fname = f"beat{beat_counter}.npy"
                    np.save(os.path.join(OUTPUT_BEATS_DIR, fname), beat)
                    writer.writerow([patient_id, fname, label])
                    beat_counter += 1

            records_done += 1
            if records_done % 500 == 0:
                print(f"Processed {records_done} records, beats: {beat_counter - 1}")

            if MAX_RECORDS is not None and records_done >= MAX_RECORDS:
                break

    print(f"Done. Records: {records_done}, Total beats: {beat_counter - 1}")


if __name__ == "__main__":
    main()
