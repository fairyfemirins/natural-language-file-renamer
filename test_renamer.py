import os
import tempfile
import pytest
from renamer import parse_command, generate_new_name, rename_files


def test_parse_command():
    assert parse_command("rename all .jpg to vacation_*.jpg") == ("*.jpg", "vacation_*.jpg")
    assert parse_command("rename every .png to screenshot_*.png") == ("*.png", "screenshot_*.png")
    
    with pytest.raises(ValueError):
        parse_command("invalid command")


def test_generate_new_name():
    assert generate_new_name("photo.jpg", "*.jpg", "vacation_*.jpg") == "vacation_photo.jpg"
    assert generate_new_name("photo.jpg", "*.jpg", "vacation_#.jpg") == "vacation_001.jpg"


def test_rename_files():
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create test files
        test_files = ["photo1.jpg", "photo2.jpg", "document.pdf"]
        for f in test_files:
            with open(os.path.join(tmpdir, f), "w") as fp:
                fp.write("")
        
        # Test dry-run
        changes = rename_files(os.path.join(tmpdir, "*.jpg"), "vacation_*.jpg", dry_run=True)
        assert len(changes) == 2
        assert not os.path.exists(os.path.join(tmpdir, "vacation_photo1.jpg"))
        
        # Test actual rename
        changes = rename_files(os.path.join(tmpdir, "*.jpg"), "vacation_*.jpg")
        assert len(changes) == 2
        assert os.path.exists(os.path.join(tmpdir, "vacation_photo1.jpg"))
        assert os.path.exists(os.path.join(tmpdir, "vacation_photo2.jpg"))
        assert os.path.exists(os.path.join(tmpdir, "document.pdf"))