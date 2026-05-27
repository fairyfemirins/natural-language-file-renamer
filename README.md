natural-language-file-renamer

A CLI tool to batch-rename files using natural language. No open-source alternative exists.

## Features
- Parse natural language commands (e.g., "rename all .jpg to vacation_*.jpg").
- Preview changes with `--dry-run`.
- Cross-platform (Linux, macOS, Windows).
- No dependencies (pure Python).

## Usage
```bash
python3 renamer.py "rename all .jpg to vacation_*.jpg"
```

## Examples
```bash
# Preview changes
python3 renamer.py "rename all .txt to backup_*.txt" --dry-run

# Rename files
python3 renamer.py "rename all photo_*.jpg to vacation_*.jpg"
```

## Installation
```bash
# Clone the repository
git clone https://github.com/Femirins/natural-language-file-renamer.git
cd natural-language-file-renamer

# Run directly (no dependencies)
python3 renamer.py "rename all .jpg to vacation_*.jpg"
```

## License
MIT