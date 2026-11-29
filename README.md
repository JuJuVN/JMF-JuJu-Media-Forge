# JuJu's Media Forge (JMF)

**JuJu's Media Forge (JMF)** is a simple, Windows-focused Python CLI built on top of `yt-dlp` for downloading YouTube video and audio straight from the terminal. JMF wraps `yt-dlp`'s capabilities in a clean, interactive workflow that automatically handles quality selection, consistent file naming, bulk queues, persistent download directories, and FFmpeg integration.

---

## Features

- **Interactive Single Downloads:** Detects all available video resolutions or audio bitrates so you can pick the exact quality you want.
- **Bulk Downloads:** Queue multiple URLs interactively in the terminal or load them from a `.txt` file, automatically grabbing the best available quality for each item.
- **Automatic Post-Processing:** Merges video and audio streams into `.mp4`, or extracts audio to `.mp3` with embedded metadata and thumbnail album art.
- **Consistent File Naming:** Automatically appends quality or bitrate tags to filenames, with optional custom naming for single downloads.
- **Persistent Download Directory:** Set, inspect, or reset a default output folder from anywhere—with automatic fallback to your current working directory.
- **FFmpeg Ready:** Automatically locates bundled FFmpeg binaries or your system `PATH` FFmpeg without manual setup.
- **Clean CLI Experience:** Live download progress percentage, pre-download confirmation prompts, and clear error messages.

---

## Requirements

- **Pre-built Release (Windows):** No external requirements—FFmpeg is bundled with the release build.
- **Running from Source:**
  - Python 3.9+
  - `yt-dlp`
  - FFmpeg (either installed on your system `PATH` or placed in `ffmpeg/bin/` at the project root)

---

## Installation

### Option 1: Pre-built Executable (Recommended for Windows)
1. Download the latest `jmf.zip` from the **Releases** tab and extract it.
2. Add the extracted `jmf/` folder to your Windows **PATH** environment variable.
3. Open a new terminal and verify the install:
   ```powershell
   jmf -h
   ```

### Option 2: Run from Source
1. Clone the repository:
   ```powershell
   git clone https://github.com/<your-username>/jujus-media-forge.git
   cd jujus-media-forge
   ```
2. Create and activate a virtual environment, then install `yt-dlp`:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   pip install yt-dlp
   ```
3. Ensure FFmpeg is available:
   - **System-wide:** `winget install Gyan.FFmpeg` (Windows) or `brew install ffmpeg` (macOS)
   - **Local:** Place `ffmpeg.exe` and `ffprobe.exe` inside `ffmpeg/bin/` at the project root.
4. Run JMF:
   ```powershell
   python src/main.py -h
   ```

---

## Usage

### Single Downloads
Download a single video or audio track:
```powershell
jmf -d "https://www.youtube.com/watch?v=..."
```
*(or `jmf --download <URL>`)*

JMF will ask whether you want **Video** or **Audio**, display the available resolutions or bitrates, and ask for confirmation before starting.

- **Video:** Downloads the best video stream at your selected resolution + best audio, then merges them into `.mp4`.
- **Audio:** Downloads the selected audio bitrate, converts it to `.mp3`, writes metadata, and embeds the video thumbnail as album art.

**Custom Filenames:**
Use `-n` / `--name` with single downloads to override the video title while keeping the quality suffix:
```powershell
jmf -d "https://www.youtube.com/watch?v=..." -n "My Custom Name"
```

### Bulk Downloads
Bulk mode skips per-video quality selection and automatically downloads the best available video (`.mp4`) or audio (`.mp3` with metadata + album art) for every link.

**Interactive Mode:**
```powershell
jmf -b
```
Enter URLs one by one and type `exit` when finished.

**Text-File Mode:**
```powershell
jmf -b ExampleURLs.txt
```
Place one URL per line in your `.txt` file (empty lines are ignored):
```text
https://www.youtube.com/watch?v=...
https://www.youtube.com/watch?v=...
https://www.youtube.com/watch?v=...
```

### Download Directory
JMF remembers your preferred download location across sessions:

```powershell
# Set a specific default folder
jmf -sd "D:\Downloads"

# Set your current terminal folder as the default
jmf -sdh

# Check the currently configured folder
jmf -cd

# Reset to use the current terminal folder (does not delete any files)
jmf -rmd
```

---

## Download Flows

**Single Download Flow:**
```text
URL
 ↓
Extract video metadata
 ↓
Choose Video / Audio
 ↓
Select resolution or bitrate
 ↓
Confirm download
 ↓
Download media
 ↓
FFmpeg post-processing (MP4 merge or MP3 + album art)
 ↓
Finished file
```

**Bulk Download Flow:**
```text
URLs (Interactive or .txt file)
 ↓
Choose Video / Audio
 ↓
Confirm download
 ↓
Download all items (Best quality)
 ↓
FFmpeg post-processing
 ↓
Finished files
```

---

## Command Reference

| Command | Description |
| :--- | :--- |
| `jmf -d <URL>` / `--download <URL>` | Download a single URL |
| `jmf -b` / `--bulk` | Interactive bulk download |
| `jmf -b <FILE>` / `--bulk <FILE>` | Bulk download URLs from a `.txt` file |
| `jmf -n <NAME>` / `--name <NAME>` | Set a custom filename (single downloads) |
| `jmf -sd <DIR>` / `--setdir <DIR>` | Set the default download directory |
| `jmf -sdh` / `--setdirhere` | Set the current directory as the default |
| `jmf -cd` / `--curdir` | Show the configured download directory |
| `jmf -rmd` / `--rmdir` | Remove the configured download directory |

---

## File Naming

JMF automatically appends quality or bitrate tags to output files in both single and bulk modes:

- **Video:** `<title> - <quality>p.mp4`
  - Example: `Minecraft Gameplay - 1080p.mp4`
  - Custom name: `My Custom Name - 1080p.mp4`
- **Audio:** `<title> - <bitrate>kbps.mp3`
  - Example: `Fujii Kaze - Kirari - 320kbps.mp3`
  - Custom name: `My Custom Name - 320kbps.mp3`

---

## Project Structure

```text
JuJu's Media Forge/
├── src/
│   ├── __init__.py
│   ├── main.py              # Entry point and CLI control flow
│   ├── cliPrompts.py        # Argparse setup, input validation, and prompts
│   ├── configManager.py     # Persistent JSON config and FFmpeg path resolution
│   └── mediaDownloader.py   # yt-dlp option builders, hooks, and download workflows
├── ExampleURLs.txt          # Sample URL list for bulk downloads
├── .gitignore
└── README.md
```

---

## FFmpeg Integration

JMF automatically resolves `ffmpeg.exe` and `ffprobe.exe` in the following order:
1. Bundled `_internal/ffmpeg/bin/` (when running a packaged PyInstaller release).
2. Local `ffmpeg/bin/` next to `jmf.exe` or at the project root (next to `src/`).
3. System `PATH` (if FFmpeg is installed globally).

---

## Configuration

JMF stores its persistent configuration in your home directory:
```text
~/.jmf_config.json
```
Currently, this file saves your configured `download_directory`. If the file is missing, unreadable, or points to a folder that no longer exists, JMF safely falls back to the current working directory.

---

## Building the Executable

To package JMF into a fast-launching `--onedir` Windows build with PyInstaller, run from the project root:

```powershell
pip install pyinstaller

# Build with FFmpeg bundled (ready to zip and share in Releases)
pyinstaller --onedir --name jmf --paths src --distpath . --add-data "ffmpeg/bin;ffmpeg/bin" src/main.py

# Or build lightweight without bundling FFmpeg (uses local ffmpeg/ or system PATH)
pyinstaller --onedir --name jmf --paths src --distpath . src/main.py
```

---

## License & Attribution

- **JuJu's Media Forge** source code is licensed under your chosen license (add a `LICENSE` file to this repository).
- **[yt-dlp](https://github.com/yt-dlp/yt-dlp)** is released into the public domain under the **Unlicense**.
- **[FFmpeg](https://ffmpeg.org/)** is licensed under the **LGPL 2.1+** or **GPL 2.0+** depending on build configuration. Any distributed release bundles containing FFmpeg binaries remain subject to FFmpeg's license terms (see `ffmpeg/LICENSE.txt` in bundled builds).