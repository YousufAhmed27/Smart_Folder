# Smart Folder System

Automatically sorts files based on type and size as soon as they are added to the Incoming folder.

## How to Use

### Option 1: Manual Run
```bash
python smart_folder.py
```

### Option 2: Task Scheduler (Automatic on File Add)
Set up Windows Task Scheduler to run the script automatically when files are added to the Incoming folder:

1. Open Task Scheduler (search "Task Scheduler" in Windows)
2. Click "Create Task" on the right
3. **General tab:**
   - Name: "Smart Folder System"
   - Check "Run whether user is logged on or not" (optional)
4. **Triggers tab:**
   - Click "New"
   - Select "On an event"
   - Log: "Microsoft-Windows-Diagnostics-Performance/Operational"
   - Source: "Folder Watcher" (or use custom event trigger)
   - **Alternative:** Use "At logon" or "At startup" for simpler setup
5. **Actions tab:**
   - Click "New"
   - Program: `Replace by the path of .bat file`
   - Start in: `Replace by the path of the Smart_Folder folder`
6. **Conditions tab:**
   - Uncheck "Start the task only if the computer is on AC power" (if needed)
7. Click OK to save

**Simpler Task Scheduler Setup:**
- Trigger: "At startup" or "At logon"
- Action: Run the .bat file
- This will sort any files in Incoming when you start your computer

## How It Works

Files are automatically organized into this structure:
```
[Category]/[Size]/[filename]
```

**Categories:**
- Documents (pdf, doc, docx, txt, etc.)
- Images (jpg, png, gif, etc.)
- Videos (mp4, avi, mkv, etc.)
- Audio (mp3, wav, flac, etc.)
- Code (py, js, html, etc.)
- Archives (zip, rar, 7z, etc.)
- Others (unrecognized file types)

**Size Categories:**
- Small: < 5MB
- Medium: 5MB - 50MB
- Large: > 50MB

## Features

- **Automatic sorting:** Files are sorted by type and size
- **Temporary file handling:** Skips .crdownload, .part, .tmp files
- **Duplicate handling:** Appends timestamp or counter if filename exists
- **Automatic folder creation:** Creates category/size folders as needed
- **Task Scheduler ready:** Use .bat file for automated execution

## Example

Drop `report.pdf` (2MB) into Incoming:
→ Moves to `Documents/Small/report.pdf`

Drop `movie.mkv` (60MB) into Incoming:
→ Moves to `Videos/Large/movie.mkv`

## Project Structure

```
smart_folder_system/
├── smart_folder.py          # Main sorting script
├── run_smart_folder.bat     # Batch file for Task Scheduler
├── create_test_files.py     # Test file generator
├── README.md                # This file
├── Incoming/                # Drop files here
├── Documents/               # Sorted documents
├── Images/                  # Sorted images
├── Videos/                  # Sorted videos
├── Audio/                   # Sorted audio
├── Code/                    # Sorted code files
├── Archives/                # Sorted archives
└── Others/                  # Other file types
```
