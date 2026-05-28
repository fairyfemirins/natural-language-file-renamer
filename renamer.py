#!/usr/bin/env python3

import argparse
import glob
import os
import re
import sys
from typing import List, Tuple


def parse_command(command: str) -> Tuple[str, str]:
    """
    Parse a natural language command into source and target patterns.
    Example: "rename all .jpg to vacation_*.jpg" -> ("*.jpg", "vacation_*.jpg")
    """
    # Normalize the command
    command = command.lower().strip()
    
    # Extract source pattern (e.g., ".jpg")
    source_match = re.search(r'(?:all|every|\*)\s+([^\s]+)', command)
    if not source_match:
        raise ValueError("Could not parse source pattern. Example: 'rename all .jpg to vacation_*.jpg'")
    source_pattern = source_match.group(1)
    
    # Extract target pattern (e.g., "vacation_*.jpg")
    target_match = re.search(r'to\s+([^\s].*)$', command)
    if not target_match:
        raise ValueError("Could not parse target pattern. Example: 'rename all .jpg to vacation_*.jpg'")
    target_pattern = target_match.group(1)
    
    return source_pattern, target_pattern


def generate_new_name(source_file: str, source_pattern: str, target_pattern: str) -> str:
    """
    Generate a new filename based on the source file and target pattern.
    Example: source_file="photo.jpg", target_pattern="vacation_*.jpg" -> "vacation_photo.jpg"
    """
    # Extract the base name (e.g., "photo" from "photo.jpg")
    base_name = os.path.splitext(os.path.basename(source_file))[0]
    
    # Replace wildcards in the target pattern with the base name
    new_name = target_pattern.replace("*", base_name)
    
    # Handle numbered sequences (e.g., "vacation_001.jpg")
    if "#" in new_name:
        # Find all files matching the source pattern to determine the sequence number
        matching_files = glob.glob(os.path.join(os.path.dirname(source_file), source_pattern))
        index = matching_files.index(source_file) + 1
        new_name = new_name.replace("#", f"{index:03d}")
    
    return new_name


def rename_files(source_pattern: str, target_pattern: str, dry_run: bool = False) -> List[Tuple[str, str]]:
    """
    Rename files matching the source pattern to the target pattern.
    Returns a list of (old_name, new_name) tuples.
    """
    changes = []
    for source_file in glob.glob(source_pattern):
        if not os.path.isfile(source_file):
            continue
        
        new_name = generate_new_name(source_file, source_pattern, target_pattern)
        new_path = os.path.join(os.path.dirname(source_file), new_name)
        
        if dry_run:
            print(f"[DRY RUN] Would rename: {source_file} -> {new_path}")
        else:
            try:
                os.rename(source_file, new_path)
                print(f"Renamed: {source_file} -> {new_path}")
            except OSError as e:
                print(f"Error renaming {source_file}: {e}", file=sys.stderr)
                continue
        
        changes.append((source_file, new_path))
    
    return changes


def main():
    parser = argparse.ArgumentParser(description="Batch-rename files using natural language.")
    parser.add_argument("command", type=str, help="Natural language command (e.g., 'rename all .jpg to vacation_*.jpg')")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without renaming")
    args = parser.parse_args()
    
    try:
        source_pattern, target_pattern = parse_command(args.command)
        rename_files(source_pattern, target_pattern, args.dry_run)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()