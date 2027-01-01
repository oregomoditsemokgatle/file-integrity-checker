
import hashlib
import json
import argparse
from pathlib import Path

TEST_FOLDER = Path("test_folder")
BASELINE_PATH = Path("evidence/baseline.json")


def hash_file(file_path):
    """Calculate the SHA-256 hash of a file."""
    sha256_hash = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256_hash.update(chunk)

    return sha256_hash.hexdigest()


def scan_folder(folder):
    """Scan a folder and return relative file paths and hashes."""
    snapshot = {}

    for file_path in sorted(folder.rglob("*")):
        if file_path.is_file():
            relative_path = str(file_path.relative_to(folder))

            try:
                snapshot[relative_path] = hash_file(file_path)
            except OSError as error:
                print(f"Could not read {relative_path}: {error}")

    return snapshot


def save_baseline(snapshot):
    """Save the trusted snapshot to JSON."""
    BASELINE_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(BASELINE_PATH, "w") as file:
        json.dump(snapshot, file, indent=4)

    print("Baseline created successfully!")


def load_baseline():
    """Load the trusted snapshot."""
    with open(BASELINE_PATH, "r") as file:
        return json.load(file)


def create_baseline():
    """Create a baseline of the test folder."""
    snapshot = scan_folder(TEST_FOLDER)
    save_baseline(snapshot)


def check_integrity():
    """Compare current files against the saved baseline."""
    if not BASELINE_PATH.exists():
        print("No baseline found. Run the baseline command first.")
        return

    baseline = load_baseline()
    current = scan_folder(TEST_FOLDER)

    baseline_files = set(baseline.keys())
    current_files = set(current.keys())

    added = current_files - baseline_files
    deleted = baseline_files - current_files
    common = current_files & baseline_files

    modified = {
        path for path in common
        if current[path] != baseline[path]
    }

    print("\nFILE INTEGRITY REPORT")
    print("=" * 45)

    print("\nADDED FILES:")
    for path in sorted(added):
        print(f"ADDED: {path}")
    if not added:
        print("None")

    print("\nMODIFIED FILES:")
    for path in sorted(modified):
        print(f"MODIFIED: {path}")
    if not modified:
        print("None")

    print("\nDELETED FILES:")
    for path in sorted(deleted):
        print(f"DELETED: {path}")
    if not deleted:
        print("None")

    if not added and not modified and not deleted:
        print("\nNo changes detected. Folder integrity verified.")


def main():
    parser = argparse.ArgumentParser(
        description="FileWatch - File Integrity Monitor"
    )

    parser.add_argument(
        "command",
        choices=["baseline", "check"],
        help="Create a baseline or check file integrity"
    )

    args = parser.parse_args()

    if args.command == "baseline":
        create_baseline()
    elif args.command == "check":
        check_integrity()


if __name__ == "__main__":
    main()
