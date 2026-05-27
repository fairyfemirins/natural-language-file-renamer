# Natural Language File Renamer

A CLI tool to batch-rename files using natural language. No open-source alternative exists.

## Note
This project is published under the authenticated namespace (`fairyfemirins`) due to GitHub CLI restrictions. A transfer to `Femirins` is pending.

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
git clone https://github.com/fairyfemirins/natural-language-file-renamer.git
cd natural-language-file-renamer

# Run directly (no dependencies)
python3 renamer.py "rename all .jpg to vacation_*.jpg"
```

## License
MIT