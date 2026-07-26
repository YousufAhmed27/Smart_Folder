#!/usr/bin/env python3
"""
Create test mock files of various sizes and extensions for testing the Smart Folder System.
"""

import os
from pathlib import Path

def create_test_file(filepath, size_kb):
    """Create a test file with specified size in KB."""
    with open(filepath, 'wb') as f:
        f.write(b'0' * size_kb * 1024)

def main():
    base_dir = Path.cwd()
    incoming_dir = base_dir / 'Incoming'
    incoming_dir.mkdir(exist_ok=True)
    
    print("Creating test files in Incoming directory...")
    
    # Small files (< 5MB)
    test_files = [
        ('document.pdf', 100),      # 100 KB
        ('image.jpg', 500),        # 500 KB
        ('video.mp4', 4000),       # 4 MB
        ('audio.mp3', 3000),       # 3 MB
        ('code.py', 10),           # 10 KB
        ('archive.zip', 2000),     # 2 MB
        ('unknown.xyz', 50),       # 50 KB (Others category)
    ]
    
    # Medium files (5MB to 50MB)
    for i in range(1, 4):
        test_files.extend([
            (f'document_{i}.docx', 6000 + i * 1000),      # 6-8 MB
            (f'image_{i}.png', 10000 + i * 2000),        # 10-14 MB
            (f'video_{i}.avi', 20000 + i * 5000),        # 20-30 MB
            (f'audio_{i}.wav', 8000 + i * 2000),         # 8-12 MB
            (f'code_{i}.js', 7000 + i * 1000),           # 7-9 MB
            (f'archive_{i}.rar', 15000 + i * 3000),      # 15-21 MB
        ])
    
    # Large files (> 50MB)
    for i in range(1, 3):
        test_files.extend([
            (f'large_video_{i}.mkv', 60000 + i * 10000),  # 60-70 MB
            (f'large_archive_{i}.7z', 80000 + i * 10000), # 80-90 MB
        ])
    
    # Temporary files (should be skipped)
    test_files.extend([
        ('downloading.crdownload', 1000),
        ('partial.part', 500),
    ])
    
    # Duplicate filename test
    test_files.append(('document.pdf', 150))  # Will conflict with first document.pdf
    
    for filename, size_kb in test_files:
        filepath = incoming_dir / filename
        create_test_file(filepath, size_kb)
        print(f"Created: {filename} ({size_kb} KB)")
    
    print(f"\nTotal test files created: {len(test_files)}")
    print(f"Location: {incoming_dir}")

if __name__ == '__main__':
    main()
