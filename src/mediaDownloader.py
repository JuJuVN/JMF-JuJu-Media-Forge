import sys
from pathlib import Path

import yt_dlp

try:
    from .cliPrompts import confirmDownload, promptChoice
    from .configManager import FFMPEG_DIRECTORY, ensureFfmpegAvailable
except ImportError:
    from cliPrompts import confirmDownload, promptChoice
    from configManager import FFMPEG_DIRECTORY, ensureFfmpegAvailable


def progressHook(data):
    if data["status"] == "downloading":
        percent = data.get("_percent_str", "0%").strip()
        print(f"\rDownloading... {percent}", end="", flush=True)


def videoPostprocessorHook(data):
    if data["status"] == "finished" and data.get("postprocessor") == "Merger":
        print(f"\nDownload completed: {data['info_dict']['filepath']}")


def audioPostprocessorHook(data):
    if data["status"] == "finished" and data.get("postprocessor") == "FFmpegExtractAudio":
        print(f"\nDownload completed: {data['info_dict']['filepath']}")


def buildVideoOptions(downloadDirectory, customName=None, quality=None):
    fileName = customName or "%(title)s"
    qualityTag = f"{quality}p" if quality else "%(height)sp"
    formatString = f"bestvideo[height={quality}]+bestaudio/best" if quality else "bestvideo+bestaudio/best"

    options = {
        "format": formatString,
        "merge_output_format": "mp4",
        "outtmpl": str(Path(downloadDirectory) / f"{fileName} - {qualityTag}.%(ext)s"),
        "quiet": True,
        "no_warnings": True,
        "noprogress": True,
        "progress_hooks": [progressHook],
        "postprocessor_hooks": [videoPostprocessorHook],
    }
    if FFMPEG_DIRECTORY is not None:
        options["ffmpeg_location"] = str(FFMPEG_DIRECTORY)
    return options


def buildAudioOptions(downloadDirectory, customName=None, bitrate=None):
    fileName = customName or "%(title)s"
    bitrateTag = f"{int(bitrate)}kbps" if bitrate else "%(abr)skbps"
    formatString = f"bestaudio[abr={bitrate}]" if bitrate else "bestaudio"

    options = {
        "format": formatString,
        "outtmpl": str(Path(downloadDirectory) / f"{fileName} - {bitrateTag}.%(ext)s"),
        "postprocessors": [
            {"key": "FFmpegExtractAudio", "preferredcodec": "mp3"},
            {"key": "FFmpegMetadata"},
            {"key": "EmbedThumbnail"},
        ],
        "writethumbnail": True,
        "quiet": True,
        "no_warnings": True,
        "noprogress": True,
        "progress_hooks": [progressHook],
        "postprocessor_hooks": [audioPostprocessorHook],
    }
    if FFMPEG_DIRECTORY is not None:
        options["ffmpeg_location"] = str(FFMPEG_DIRECTORY)
    return options


def fetchVideoInfo(url):
    with yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True}) as ydl:
        return ydl.extract_info(url, download=False)


def collectBulkUrls(bulkArg):
    urls = []

    if isinstance(bulkArg, str):
        txtFile = Path(bulkArg)
        if not txtFile.exists():
            print(f"File not found: {txtFile}")
            sys.exit(1)
        if txtFile.suffix.lower() != ".txt":
            print("Please provide a .txt file.")
            sys.exit(1)

        try:
            with open(txtFile, "r", encoding="utf-8") as file:
                urls = [line.strip() for line in file if line.strip()]
        except OSError as error:
            print(f"Could not read file: {error}")
            sys.exit(1)

        print(f"Loaded {len(urls)} URLs from {txtFile.name}.")
    else:
        print('Enter URLs one by one.\nType "exit" when you are done.\n')
        while True:
            url = input("URL: ").strip()
            if url.lower() == "exit":
                break
            if url:
                urls.append(url)

    if not urls:
        print("No URLs entered.")
        sys.exit(0)

    return urls


def runBulkDownload(bulkArg, downloadDirectory):
    ensureFfmpegAvailable()
    urls = collectBulkUrls(bulkArg)

    print("\nWhat do you want to download?\n1. Video\n2. Audio")
    mediaChoice = promptChoice("Select an option: ", 2)

    if mediaChoice == 1:
        ydlOpts = buildVideoOptions(downloadDirectory)
        description = "best quality video"
    else:
        ydlOpts = buildAudioOptions(downloadDirectory)
        description = "best quality audio with album art"

    confirmDownload(f"{len(urls)} files ({description})", downloadDirectory)

    for url in urls:
        currentInfo = fetchVideoInfo(url)
        print(f"\nDownloading {currentInfo['title']}...")
        with yt_dlp.YoutubeDL(ydlOpts) as ydl:
            ydl.download([url])

    print("\nAll downloads completed.")


def runSingleDownload(url, customName, downloadDirectory):
    ensureFfmpegAvailable()
    info = fetchVideoInfo(url)
    formats = info["formats"]

    print("\nWhat do you want to download?\n1. Video\n2. Audio")
    mediaChoice = promptChoice("Select an option: ", 2)

    if mediaChoice == 1:
        qualities = sorted(
            {f["height"] for f in formats if f.get("vcodec") != "none" and f.get("height")},
            reverse=True
        )
        if not qualities:
            print("No video formats available for this URL.")
            sys.exit(1)

        print("\nAvailable qualities:")
        for index, quality in enumerate(qualities, start=1):
            print(f"{index}. {quality}p")

        selectedIndex = promptChoice("Please select your desired quality: ", len(qualities))
        selectedQuality = qualities[selectedIndex - 1]

        ydlOpts = buildVideoOptions(downloadDirectory, customName, selectedQuality)
        description = f"{selectedQuality}p video"
    else:
        bitrates = sorted(
            {f["abr"] for f in formats if f.get("acodec") != "none" and f.get("abr")},
            reverse=True
        )
        if not bitrates:
            print("No audio formats available for this URL.")
            sys.exit(1)

        print("\nAvailable qualities:")
        for index, bitrate in enumerate(bitrates, start=1):
            print(f"{index}. {int(bitrate)} Kbps")

        selectedIndex = promptChoice("Please select your desired bitrate: ", len(bitrates))
        selectedBitrate = bitrates[selectedIndex - 1]

        ydlOpts = buildAudioOptions(downloadDirectory, customName, selectedBitrate)
        description = f"{int(selectedBitrate)}kbps audio with album art"

    confirmDownload(f"{info['title']} - {description}", downloadDirectory)

    print(f"\nDownloading {info['title']}...")
    with yt_dlp.YoutubeDL(ydlOpts) as ydl:
        ydl.download([url])

    print("\nAll downloads completed.")