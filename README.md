# JuJu's Media Forge (JMF)

**JuJu's Media Forge (JMF)** is a simple, cross-platform (Windows & Linux) Python CLI built on top of `yt-dlp` for downloading YouTube video and audio straight from the terminal. JMF wraps `yt-dlp`'s capabilities in a clean, interactive workflow that automatically handles quality selection, consistent file naming, bulk queues, persistent download directories, and FFmpeg integration.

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
- **Running from Source (Windows & Linux):**
  - Python 3.9+
  - `yt-dlp`
  - FFmpeg (`ffmpeg` and `ffprobe` on your system `PATH` or inside `ffmpeg/bin/` at the project root)

---

## Installation

### Linux

#### Option 1: Quick Install Script (Recommended)
1. Install FFmpeg via your package manager:
   - Arch Linux: `sudo pacman -S ffmpeg`
   - Debian / Ubuntu: `sudo apt install ffmpeg`
   - Fedora: `sudo dnf install ffmpeg`
2. Run the installer:
   ```bash
   chmod +x install.sh
   ./install.sh
   jmf -h
   ```

#### Option 2: `pipx` or Virtual Environment
```bash
pipx install .
```
Or manually:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install .
jmf -h
```

### Windows

#### Option 1: Pre-built Executable
1. Download the latest `jmf.zip` from the **Releases** tab and extract it.
2. Add the extracted `jmf/` folder to your Windows **PATH** environment variable.
3. Open a new terminal and verify the install:
   ```powershell
   jmf -h
   ```

#### Option 2: Run from Source
1. Clone the repository:
   ```powershell
   git clone https://github.com/JuJuVN/JMF-JuJu-Media-Forge.git
   cd JMF-JuJu-Media-Forge
   ```
2. Create and activate a virtual environment, then install the package:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   pip install .
   ```
3. Ensure FFmpeg is available:
   - **System-wide:** `winget install Gyan.FFmpeg`
   - **Local:** Place `ffmpeg.exe` and `ffprobe.exe` inside `ffmpeg/bin/` at the project root.
4. Run JMF:
   ```powershell
   jmf -h
   ```

---

## Usage

### Single Downloads
Download a single video or audio track:
```bash
jmf -d "https://www.youtube.com/watch?v=..."
```

With a custom filename:
```bash
jmf -d "https://www.youtube.com/watch?v=..." -n "My Custom Name"
```

### Bulk Downloads
Bulk mode skips per-video quality selection and automatically downloads the best available video (`.mp4`) or audio (`.mp3` with metadata + album art) for every link.

**Interactive Mode:**
```bash
jmf -b
```

**Text-File Mode:**
```bash
jmf -b ExampleURLs.txt
```

### Download Directory
```bash
jmf -sd "$HOME/Downloads"
jmf -sdh
jmf -cd
jmf -rmd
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

## FFmpeg Integration

JMF automatically resolves `ffmpeg` and `ffprobe` (`ffmpeg.exe` and `ffprobe.exe` on Windows) in the following order:
1. Bundled `_internal/ffmpeg/bin/` (when running a packaged PyInstaller release).
2. Local `ffmpeg/bin/` next to the executable or at the project root (next to `src/`).
3. System `PATH` (if FFmpeg is installed globally).

---

## Configuration

JMF stores its persistent configuration in:
- **Linux:** `$XDG_CONFIG_HOME/jmf/config.json` (defaults to `~/.config/jmf/config.json`)
- **Windows:** `~/.jmf_config.json`

If the file is missing, unreadable, or points to a folder that no longer exists, JMF safely falls back to the current working directory.

---

## Building the Executable

### Linux
```bash
pip install pyinstaller
pyinstaller --onedir --name jmf --paths src --distpath . src/main.py
```

With local FFmpeg bundled:
```bash
pyinstaller --onedir --name jmf --paths src --distpath . --add-data "ffmpeg/bin:ffmpeg/bin" src/main.py
```

### Windows
```powershell
pip install pyinstaller
pyinstaller --onedir --name jmf --paths src --distpath . --add-data "ffmpeg/bin;ffmpeg/bin" src/main.py
```

---

## License & Attribution

- **JuJu's Media Forge** source code is licensed under MIT license.
- **[yt-dlp](https://github.com/yt-dlp/yt-dlp)** is released into the public domain under the **Unlicense**.
- **[FFmpeg](https://ffmpeg.org/)** is licensed under the **LGPL 2.1+** or **GPL 2.0+** depending on build configuration.
