import hashlib
import os
import sys

BASELINE_FILE = "file-hashes_baseline.txt"
FILES_TO_MONITOR = ["config.ini", "main_script.py", "database_schema.sql"]

def hash_file(filepath):
    """Generate the Sha256 hash for a given file, reading it in chunks.""" 
    if not os.path.exists(filepath):
        print(f"error: file not found at {filepath}", file=sys.stderr)
        return None 
    
    hasher = hashlib.sha256()
    try:
        with open(filepath, "rb") as file:
            
            chunk = file.read(65536)
            while len(chunk) > 0:
                hasher.update(chunk)
                chunk = file.read(65536)
        return hasher.hexdigest()
    except Exception as e:
        print(f"error processing {filepath}: {e}", file=sys.stderr)
        return None
    
def create_baseline():
    """Generates the baseline hash for all monitored files and save them."""
    print("...CREATING NEW BASELINE...")

    baseline_data = {}
    
    monitor_list = [f for f in FILES_TO_MONITOR if os.path.exists(f)]

    if not monitor_list:
        print("No files no monitor were found. Please creat dummy files or adjust the FILES_TO_MONITOR list.")
        return
    
    for filename in monitor_list:
        file_hash = hash_file(filename)

        if file_hash:
            baseline_data[filename] = file_hash
            print(f"Generated hash for{filename}: {file_hash}")

    try:
        with open(BASELINE_FILE, 'w') as f:
            for filename, file_hash in baseline_data.items():
                f.write(f"{filename},{file_hash}\n")
        print(f"\nSUCCESS: Baseline created and savedto {BASELINE_FILE}")
    except Exception as e:
        print(f"ERROR: Could not write baseline file: {e}")

def verify_integrity():
    """Compares current file hashes against the saved baseline."""
    print("...VERIFYING INTEGRITY...")

    if not os.path.exists(BASELINE_FILE):
        print(f"ERROR: Baseline file not found at {BASELINE_FILE}. Run creat first.")
        return
    
    baseline = {}
    try:
        with open(BASELINE_FILE, 'r') as f:
            for line in f:
                filename, file_hash = line.strip().split(',')
                baseline[filename] = file_hash
    except Exception as e:
        print(f"ERROR: Could not read baseline file: {e}")
        return  
    
    changes_detected = False

    for filename, baseline_hash in baseline.items():
        current_hash = hash_file(filename)
        
        if current_hash is None:
            print(f"WARNING: {filename} is missing!")
            changes_detected = True
        elif current_hash != baseline_hash:
            print(f"ALERT: {filename} has been modified!")
            print(f"  Baseline Hash: {baseline_hash}")
            print(f"  Current Hash: {current_hash}")
            changes_detected = True
        else:
            print(f"ok:{filename} integrity confirmed.")
        if not changes_detected:
            print("\INTEGRITY CHECK COMPLETE: All monitored files are unchaged.")


def main():

    if not all(os.path.exists(f) for f in FILES_TO_MONITOR):
        print("creating dummy files for demostration...")
        for f in FILES_TO_MONITOR:
            with open(f, 'w') as fh:
                fh.write(f"initial content for {f}\n")

    print("\n...FILE INTEGRITY CHECKER...")
    print("commands: [create] to make baseline, [verify] to check integrity, [exit]")

    while True:
        command = input("> ").strip().lower()

        if command == "create":
            create_baseline()
        elif command == "verify":
            verify_integrity()
        elif command == "exit":
            print("Exiting...")
            break
        else:
            print("Invalid command. Use [create], [verify], or [exit].")

if __name__ == "__main__":
    main()
    
           
