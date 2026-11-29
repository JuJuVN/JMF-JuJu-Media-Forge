from cliPrompts import createParser
from configManager import (
    handleDirectoryCommands,
    loadConfig,
    resolveDownloadDirectory,
)
from mediaDownloader import runBulkDownload, runSingleDownload


def main():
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


if __name__ == "__main__":
    main()