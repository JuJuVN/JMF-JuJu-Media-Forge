import argparse
import sys


def createParser():
    parser = argparse.ArgumentParser(
        prog="jmf",
        description="JuJu's Media Forge"
    )
    parser.add_argument(
        "-d", "--download",
        metavar="URL",
        help="Download a video from a URL"
    )
    parser.add_argument(
        "-b", "--bulk",
        nargs="?",
        const=True,
        metavar="FILE",
        help="Download multiple URLs, optionally from a .txt file"
    )
    parser.add_argument(
        "-n", "--name",
        metavar="NAME",
        help="Set a custom filename"
    )
    parser.add_argument(
        "-sd", "--setdir",
        metavar="DIRECTORY",
        help="Set the default download directory"
    )
    parser.add_argument(
        "-sdh", "--setdirhere",
        action="store_true",
        help="Set the current directory as the default download directory"
    )
    parser.add_argument(
        "-rmd", "--rmdir",
        action="store_true",
        help="Remove the default download directory"
    )
    parser.add_argument(
        "-cd", "--curdir",
        action="store_true",
        help="Show the current JMF download directory"
    )
    return parser


def promptChoice(promptText, maxOption):
    try:
        choice = int(input(promptText))
        if 1 <= choice <= maxOption:
            return choice
    except ValueError:
        pass

    print("Please enter a valid option.")
    sys.exit(1)


def confirmDownload(summaryText, downloadDirectory):
    print(f"\nYou are about to download:\n{summaryText}")
    print(f"Directory: {downloadDirectory}")
    confirmation = input("\nAre you sure you want to download? (y/n): ")

    if confirmation.strip().lower() != "y":
        print("Download cancelled.")
        sys.exit(0)