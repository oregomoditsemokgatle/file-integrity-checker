
import hashlib
import json
from pathlib import Path


TEST_FOLDER = Path("test_folder")
BASELINE_PATH = Path("evidence/baseline.json")


def hash_file(file_path):
    """Calculate the SHA-256 hash of a file."""
    sha256_hash = hashlib.sha256()

    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(4096)

            if not chunk:
                break

            sha256_hash.update(chunk)

    return sha256_hash.hexdigest()


def save_baseline(baseline):
    """Save trusted file hashes."""
    with open(BASELINE_PATH, "w") as file:
        json.dump(baseline, file, indent=4)


def load_baseline():
    """Load previously saved hashes."""
    with open(BASELINE_PATH, "r") as file:
        return json.load(file)


def create_baseline():
    """Create a baseline from current files."""
    baseline = {}

    for file_path in sorted(TEST_FOLDER.glob("*.txt")):
        try:
            baseline[file_path.name] = hash_file(file_path)
        except OSError as error:
            print(f"Could not read {file_path.name}: {error}")

    save_baseline(baseline)
    print("Baseline created successfully!")


def check_integrity():
    """Compare current files with the trusted baseline."""
    baseline = load_baseline()
    current_files = set()

    print("\nFILE INTEGRITY CHECK")
    print("=" * 50)

    for file_path in sorted(TEST_FOLDER.glob("*.txt")):
        current_files.add(file_path.name)

        try:
            current_hash = hash_file(file_path)
        except OSError as error:
            print(f"ERROR: {file_path.name}: {error}")
            continue

        if file_path.name not in baseline:
            print(f"NEW FILE: {file_path.name}")

        elif current_hash == baseline[file_path.name]:
            print(f"UNCHANGED: {file_path.name}")

        else:
            print(f"MODIFIED: {file_path.name}")

    for filename in baseline:
        if filename not in current_files:
            print(f"MISSING: {filename}")


def main():
    BASELINE_PATH.parent.mkdir(parents=True, exist_ok=True)

    if not BASELINE_PATH.exists():
        print("No baseline found. Creating one...")
        create_baseline()
    else:
        check_integrity()


if __name__ == "__main__":
    main()
