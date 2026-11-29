import sys

try:
    from .cliPrompts import createParser
    from .configManager import (
        handleDirectoryCommands,
        loadConfig,
        resolveDownloadDirectory,
    )
    from .mediaDownloader import runBulkDownload, runSingleDownload
except ImportError:
    from cliPrompts import createParser
    from configManager import (
        handleDirectoryCommands,
        loadConfig,
        resolveDownloadDirectory,
    )
    from mediaDownloader import runBulkDownload, runSingleDownload


def main():
    try:
        parser = createParser()
        args = parser.parse_args()
        config = loadConfig()

        if handleDirectoryCommands(args, config):
            return

        downloadDirectory = resolveDownloadDirectory(config)

        if args.bulk:
            runBulkDownload(args.bulk, downloadDirectory)
        elif args.download:
            runSingleDownload(args.download, args.name, downloadDirectory)
        else:
            parser.print_help()
    except (KeyboardInterrupt, EOFError):
        print("\nOperation cancelled.")
        sys.exit(130)


if __name__ == "__main__":
    main()
