# 15-113 Showcase Generator

An automated video pipeline that converts a Google Sheet of student video submissions into a project showcase compilation. This tool parses submission data, downloads videos from YouTube or Google Drive, trims them to specified segments, and stitches everything together with a custom title card and overlay graphics.

## Features

- **Automatic Video Download**: Supports YouTube and Google Drive video links
- **Precise Trimming**: Extract specific time ranges from each video submission
- **Custom Title Card**: Branded opening slide with project details
- **Project Overlays**: Displays project names on a stylized bar at the bottom of each clip
- **Audio Background**: Adds background music with fade-out effect
- **Batch Processing**: Process entire submission sheets in one command
- **Manual Fallback**: Handles download failures with manual upload prompts
- **Cleanup**: Automatically removes temporary files after processing

## Setup

### Prerequisites

- Python 3.8+
- Node.js 14+ (required for yt-dlp YouTube downloads)
- Required Python packages: `moviepy`, `yt-dlp`, `gdown`

### Installation

1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd 113-showcase-generator
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Prepare your assets folder as needed:

## Usage

### 1. Prepare Your Submission Sheet

Export your Google Sheet as a CSV file with the following column headers:

| Project Name | Video Link | Start Time (MM:SS) | End Time (MM:SS) |
|---|---|---|---|
| Project A | https://www.youtube.com/watch?v=... | 0:15 | 0:45 |
| Project B | https://drive.google.com/file/d/... | 1:30 | 2:00 |

- **Video Link**: YouTube URL or Google Drive file link.
- **Start/End Time**: Duration in MM:SS format (e.g., `1:30` for 1 minute 30 seconds)

**IMPORTANT**: Google Drive links will only work if permissions is "Anyone can view this file"

Save this in `data/input` as a csv file and update `INPUT` in `config/constants.py`

### 2. Configure Settings

Edit `config/constants.py` to customize

### 3. Run the Script

```bash
python src/main.py
```

The script will:
1. Read your CSV file
2. Download all videos
3. Trim each to the specified time range
4. Create a title card
5. Add project overlays to each clip
6. Compile everything into a final video
7. Clean up temporary files

### Handling Download Failures

If a video fails to download automatically, the script will prompt you to manually upload it. Simply place the video file at the specified path and confirm when prompted.

## Output

Your final compiled video will be saved to the path specified in `OUTPUT`.

The output video will be:
- **Resolution**: 1920x1080 (Full HD)
- **Codec**: H.264 (libx264)
- **Audio Codec**: AAC
- **Frame Rate**: 24 FPS (configurable)

## Project Structure

```
113-showcase-generator/
├── config/
│   └── constants.py       # Configuration settings
├── src/
│   ├── main.py           # Entry point
│   ├── parser.py         # CSV parsing logic
│   └── assembler.py      # Video processing & compilation
├── data/
│   ├── input/            # Place your CSV here
│   ├── output/           # Compiled video saved here
│   └── temp/             # Temporary downloaded videos (auto-created)
├── assets/
│   ├── audio/            # Background music
│   ├── fonts/            # Custom fonts
│   └── imgs/             # Logo and icons
├── requirements.txt      # Python dependencies
├── README.md             # This file
└── .gitignore           # Git ignore rules
```
