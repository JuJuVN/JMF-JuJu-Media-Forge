import json
import os
import shutil
import sys
from pathlib import Path


def getConfigFile():
    if os.name == "nt":
        return Path.home() / ".jmf_config.json"
    xdgConfigHome = os.environ.get("XDG_CONFIG_HOME")
    if xdgConfigHome:
        return Path(xdgConfigHome) / "jmf" / "config.json"
    return Path.home() / ".config" / "jmf" / "config.json"


CONFIG_FILE = getConfigFile()


def isExecutableFile(path):
    return path.is_file() and os.access(path, os.X_OK)


def getFfmpegDirectory():
    candidates = []
    ffmpegBin = "ffmpeg.exe" if os.name == "nt" else "ffmpeg"
    ffprobeBin = "ffprobe.exe" if os.name == "nt" else "ffprobe"

    if getattr(sys, "frozen", False):
        exeDir = Path(sys.executable).resolve().parent
        if hasattr(sys, "_MEIPASS"):
            candidates.append(Path(sys._MEIPASS) / "ffmpeg" / "bin")
        candidates.append(exeDir / "ffmpeg" / "bin")
        candidates.append(exeDir.parent / "ffmpeg" / "bin")
    else:
        candidates.append(Path(__file__).resolve().parent.parent / "ffmpeg" / "bin")

    for path in candidates:
        if isExecutableFile(path / ffmpegBin) and isExecutableFile(path / ffprobeBin):
            return path

    if shutil.which("ffmpeg") and shutil.which("ffprobe"):
        return None

    return None


FFMPEG_DIRECTORY = getFfmpegDirectory()


def ensureFfmpegAvailable():
    if FFMPEG_DIRECTORY is not None:
        return
    if shutil.which("ffmpeg") and shutil.which("ffprobe"):
        return
    print("Error: ffmpeg and ffprobe are required but were not found in PATH.")
    print("Install ffmpeg using your Linux package manager (e.g. pacman -S ffmpeg, apt install ffmpeg, dnf install ffmpeg).")
    sys.exit(1)


def loadConfig():
    if not CONFIG_FILE.exists():
        return {}

    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}


def saveConfig(config):
    CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_FILE, "w", encoding="utf-8") as file:
        json.dump(config, file, indent=4)


def resolveDownloadDirectory(config):
    if "download_directory" not in config:
        return Path.cwd()

    savedDirectory = Path(config["download_directory"])
    if not savedDirectory.exists():
        print("Warning: Configured download directory no longer exists.")
        print("Using the current directory instead.")
        return Path.cwd()

    return savedDirectory


def handleDirectoryCommands(args, config):
    if args.setdir:
        targetDirectory = Path(args.setdir).expanduser().resolve()
        if not targetDirectory.exists():
            print(f"Directory does not exist: {targetDirectory}")
            return True
        if not targetDirectory.is_dir():
            print(f"Not a directory: {targetDirectory}")
            return True

        config["download_directory"] = str(targetDirectory)
        saveConfig(config)
        print(f"Download directory set to:\n{targetDirectory}")
        return True

    if args.setdirhere:
        targetDirectory = Path.cwd().resolve()
        config["download_directory"] = str(targetDirectory)
        saveConfig(config)
        print(f"Download directory set to:\n{targetDirectory}")
        return True

    if args.rmdir:
        if "download_directory" in config:
            del config["download_directory"]
            saveConfig(config)
            print("Download directory removed.")
            print("JMF will now download into the current directory.")
        else:
            print("Directory not initialized yet.")
        return True

    if args.curdir:
        if "download_directory" in config:
            print(f"Current JMF download directory:\n{config['download_directory']}")
        else:
            print("Directory not initialized yet.")
        return True

    return False