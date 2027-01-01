
import json
from filewatch import hash_file, scan_folder, save_baseline, load_baseline


def test_hash_file(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("Hello World")

    result = hash_file(file)

    assert len(result) == 64


def test_scan_folder(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("Testing")

    result = scan_folder(tmp_path)

    assert "sample.txt" in result


def test_scan_subfolder(tmp_path):
    subfolder = tmp_path / "nested"
    subfolder.mkdir()

    file = subfolder / "sample.txt"
    file.write_text("Nested file")

    result = scan_folder(tmp_path)

    assert "nested/sample.txt" in result


def test_save_and_load_baseline(tmp_path, monkeypatch):
    import filewatch

    baseline_path = tmp_path / "baseline.json"
    monkeypatch.setattr(filewatch, "BASELINE_PATH", baseline_path)

    test_data = {"sample.txt": "abc123"}

    save_baseline(test_data)
    result = load_baseline()

    assert result == test_data


def test_modified_file_detection(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("Original content")

    original = scan_folder(tmp_path)

    file.write_text("Modified content")

    updated = scan_folder(tmp_path)

    assert original["sample.txt"] != updated["sample.txt"]


def test_added_file_detection(tmp_path):
    original = scan_folder(tmp_path)

    file = tmp_path / "new.txt"
    file.write_text("New file")

    updated = scan_folder(tmp_path)

    assert "new.txt" not in original
    assert "new.txt" in updated


def test_deleted_file_detection(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_text("Temporary file")

    original = scan_folder(tmp_path)

    file.unlink()

    updated = scan_folder(tmp_path)

    assert "sample.txt" in original
    assert "sample.txt" not in updated
