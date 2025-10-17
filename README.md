# 🛡️ File Integrity Monitor (FIM) 📂

[![Python Badge](https://img.shields.io/badge/Language-Python-blue)](https://www.python.org/) [![SHA256 Badge](https://img.shields.io/badge/Hashing-SHA256-orange)](https://en.wikipedia.org/wiki/SHA-2)

A command-line Python utility designed to monitor the integrity of critical system files. It uses the secure **SHA-256** hashing algorithm to establish a trusted baseline and detect unauthorized modifications, deletions, or corruptions.

---

## ✨ Features

* **Integrity Verification:** Compares current file hashes against a saved baseline to detect tampering.
* **Secure Hashing:** Utilizes the robust **SHA-256** algorithm, reading files in optimized chunks.
* **Anomaly Reporting:** Clearly reports files that are **Modified** or **Missing**.
* **Demonstration Setup:** Automatically creates dummy files if the monitored files are not found, making initial testing easy.

---

## 🧠 What I Learned from This Project

This project provided hands-on experience in critical security and programming concepts:

* **Data Integrity Enforcement:** Directly implemented the **Integrity** principle of the CIA triad by creating a repeatable process to detect unauthorized changes to critical files.
* **Cryptography in Defense:** Gained practical understanding of **cryptographic hashing (SHA-256)** and its role in creating a tamper-proof "fingerprint" (the baseline) for security monitoring.
* **Defensive Automation:** Developed a complete **File Integrity Monitoring (FIM)** tool, demonstrating proficiency in automating a key defensive security control.
* **Error Handling:** Implemented robust file I/O and existence checks (`os.path.exists` and `try/except`) to handle runtime errors gracefully.

---

## 🚀 Getting Started

### Prerequisites

You only need **Python 3** installed on your system.

### Usage

1.  Save the code as `integrity_checker.py`.
2.  Run the script directly from your terminal:

    ```bash
    python integrity_checker.py
    ```

### Command Overview

The checker runs interactively, accepting three commands:

| Command | Action | Security Context |
| :--- | :--- | :--- |
| **`create`** | Scans the files defined in `FILES_TO_MONITOR` and saves their current hashes to `file-hashes_baseline.txt`. **(Establish the Trusted State)** |
| **`verify`** | Reads the baseline and compares the current hash of each file against the stored hash. |
| **`exit`** | Closes the program. |

---

## 💻 Code Structure

| Function | Purpose |
| :--- | :--- |
| `hash_file(filepath)` | Calculates the SHA-256 hash, optimized to read large files in **64KB chunks** to conserve memory. |
| `create_baseline()` | Iterates through the monitored list, calls `hash_file`, and saves the results in a comma-separated format to the `BASELINE_FILE`. |
| `verify_integrity()` | Loads the baseline and checks for **Modification** (hash mismatch) or **Deletion** (file not found). |
| `main()` | Provides the command-line interface and creates dummy files if needed for demonstration. |

---

## 💡 Areas for Improvement (Future Work)

* **New File Detection:** The current script does not detect new, unauthorized files added to the monitored directory. This can be added by comparing the current file list against the baseline keys.
* **Timestamping:** Include a timestamp for the last modification time of the file in the baseline to filter out legitimate changes (e.g., automated system patches).