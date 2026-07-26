#!/usr/bin/env python3
"""
Smart Folder System - Automatically sorts files based on type and size.
Monitors an Incoming directory and moves files to categorized subdirectories.
"""

import os
import shutil
import time
from pathlib import Path
from datetime import datetime
import sys

# File type categories based on extensions
FILE_CATEGORIES = {
    "Documents": [
        ".pdf",
        ".doc",
        ".docx",
        ".txt",
        ".rtf",
        ".odt",
        ".xls",
        ".xlsx",
        ".ppt",
        ".pptx",
        ".csv",
    ],
    "Images": [
        ".jpg",
        ".jpeg",
        ".png",
        ".gif",
        ".bmp",
        ".tiff",
        ".svg",
        ".webp",
        ".ico",
    ],
    "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm", ".m4v"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma", ".m4a"],
    "Code": [
        ".py",
        ".js",
        ".html",
        ".css",
        ".java",
        ".cpp",
        ".c",
        ".h",
        ".php",
        ".rb",
        ".go",
        ".rs",
        ".ts",
        ".jsx",
        ".tsx",
        ".vue",
    ],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz"],
}

# Temporary file extensions to ignore
TEMP_EXTENSIONS = [".crdownload", ".part", ".tmp", ".download"]


def get_file_category(filename):
    """Determine the category of a file based on its extension."""
    ext = Path(filename).suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"


def get_size_category(file_size_bytes):
    """Determine the size category of a file."""
    if file_size_bytes < 5 * 1024 * 1024:  # < 5MB
        return "Small"
    elif file_size_bytes < 50 * 1024 * 1024:  # 5MB to 50MB
        return "Medium"
    else:  # > 50MB
        return "Large"


def is_temporary_file(filename):
    """Check if a file is a temporary download file."""
    ext = Path(filename).suffix.lower()
    return ext in TEMP_EXTENSIONS


def handle_duplicate_filename(destination_path):
    """Handle duplicate filenames by appending a timestamp or counter."""
    if not destination_path.exists():
        return destination_path

    base = destination_path.stem
    ext = destination_path.suffix
    parent = destination_path.parent

    # Try with timestamp first
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    new_path = parent / f"{base}_{timestamp}{ext}"

    if not new_path.exists():
        return new_path

    # If timestamp still conflicts, use counter
    counter = 1
    while True:
        new_path = parent / f"{base}_{counter}{ext}"
        if not new_path.exists():
            return new_path
        counter += 1


def process_file(file_path, base_dir):
    """Process a single file: categorize and move it."""
    try:
        file_path = Path(file_path)

        # Skip temporary files
        if is_temporary_file(file_path.name):
            print(f"Skipping temporary file: {file_path.name}")
            return

        # Skip directories
        if not file_path.is_file():
            return

        # Get file info
        file_size = file_path.stat().st_size
        category = get_file_category(file_path.name)
        size_category = get_size_category(file_size)

        # Create destination directory structure
        dest_dir = base_dir / category / size_category
        dest_dir.mkdir(parents=True, exist_ok=True)

        # Handle duplicate filenames
        dest_path = handle_duplicate_filename(dest_dir / file_path.name)

        # Move the file
        shutil.move(str(file_path), str(dest_path))
        print(f"Moved: {file_path.name} -> {category}/{size_category}/")

    except Exception as e:
        print(f"Error processing {file_path}: {e}")


def scan_and_process(incoming_dir, base_dir):
    """Scan the incoming directory and process all files."""
    incoming_path = Path(incoming_dir)

    if not incoming_path.exists():
        print(f"Incoming directory does not exist: {incoming_dir}")
        return

    print(f"Scanning {incoming_dir} for files...")

    for item in incoming_path.iterdir():
        process_file(item, base_dir)


def main():
    """Main entry point - runs once and exits."""
    # Use current directory as base
    base_dir = Path.cwd()
    incoming_dir = base_dir / "Incoming"

    print("Smart Folder System")
    print(f"Base directory: {base_dir}")
    print(f"Incoming directory: {incoming_dir}")
    print("-" * 50)

    # Create Incoming directory if it doesn't exist
    incoming_dir.mkdir(exist_ok=True)

    # Process files
    scan_and_process(incoming_dir, base_dir)

    print("-" * 50)
    print("Processing complete!")


if __name__ == "__main__":
    main()
