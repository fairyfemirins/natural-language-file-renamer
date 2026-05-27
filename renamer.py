#!/usr/bin/env python3
"""
Natural Language File Renamer

A CLI tool to batch-rename files using natural language commands.
Example: "rename all .jpg to vacation_2026_*.jpg"
"""

import os
import re
import glob
import argparse
from typing import List, Tuple


def parse_command(command: str) -> Tuple[str, str, str]:
    """
    Parse natural language command into source pattern, target pattern, and file type.
    Example: "rename all .jpg to vacation_2026_*.jpg" -> ("*.jpg", "vacation_2026_*.jpg", ".jpg")
    """
    # Regex to extract source, target, and file type
    pattern = r"rename (?:all|every) (.+?) to (.+?)(?:\.|$)"
    match = re.search(pattern, command, re.IGNORECASE)
    if not match:
        raise ValueError("Invalid command format. Use: 'rename all <source> to <target>'")
    
    source = match.group(1).strip()
    target = match.group(2).strip()
    
    # Default to *.ext if source is a file type (e.g., ".jpg")
    if source.startswith("."):
        source = f"*{source}"
    
    return source, target, source


def generate_new_name(old_name: str, source: str, target: str) -> str:
    """
    Generate new filename by replacing source pattern with target pattern.
    Example: old_name="photo.jpg", source="*.jpg", target="vacation_*.jpg" -> "vacation_photo.jpg"
    """
    # Escape regex special chars in source and target
    source_regex = re.escape(source).replace("\\*", "(.*)")
    
    # Replace * in target with captured groups from source
    def replace_match(match):
        groups = match.groups()
        new_name = target
        for i, group in enumerate(groups, 1):
            new_name = new_name.replace("*", group, 1)
        return new_name
    
    new_name = re.sub(source_regex, replace_match, old_name)
    return new_name


def rename_files(source: str, target: str, dry_run: bool = False) -> List[Tuple[str, str]]:
    """
    Rename files matching source pattern to target pattern.
    Returns list of (old_name, new_name) tuples.
    """
    renamed = []
    if not glob.glob(source):
        print(f"No files matched: {source}")
        return []
    
    for old_path in glob.glob(source):
        old_name = os.path.basename(old_path)
        new_name = generate_new_name(old_name, source, target)
        new_path = os.path.join(os.path.dirname(old_path), new_name)
        
        if dry_run:
            print(f"[DRY RUN] {old_name} -> {new_name}")
        else:
            os.rename(old_path, new_path)
            print(f"Renamed: {old_name} -> {new_name}")
        
        renamed.append((old_name, new_name))
    
    return renamed


def main():
    parser = argparse.ArgumentParser(description="Batch-rename files using natural language.")
    parser.add_argument("command", type=str, help="Natural language command (e.g., 'rename all .jpg to vacation_*.jpg')")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without renaming")
    args = parser.parse_args()
    
    try:
        source, target, _ = parse_command(args.command)
        rename_files(source, target, args.dry_run)
    except ValueError as e:
        print(f"Error: {e}")
        print("Example usage: renamer.py 'rename all .jpg to vacation_*.jpg'")


if __name__ == "__main__":
    main()