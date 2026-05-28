# Natural Language File Renamer

A CLI tool to batch-rename files using natural language (e.g., "rename all .jpg to vacation_2026_*.jpg").

## Features
- **Natural Language Parsing**: Understands commands like "rename all .jpg to vacation_*.jpg".
- **Dry-Run Mode**: Preview changes before applying them.
- **Regex Support**: Use wildcards (`*`) and numbered sequences (`#`).
- **Cross-Platform**: Works on Linux, macOS, and Windows.

## Installation
```bash
pip install --user natural-language-file-renamer
```

## Usage
```bash
python3 renamer.py "rename all .jpg to vacation_*.jpg"
```

### Examples
```bash
# Rename all .jpg files to vacation_001.jpg, vacation_002.jpg, etc.
python3 renamer.py "rename all .jpg to vacation_#.jpg"

# Preview changes without renaming
python3 renamer.py --dry-run "rename all .png to screenshot_*.png"
```

## Technical Architecture
- **Language**: Python 3.10+
- **Dependencies**: None (uses built-in modules: `argparse`, `re`, `glob`, `os`)
- **Testing**: Manual testing (see `test_renamer.py` for unit tests).

## License
MIT