#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="${PROJECT_DIR}/.venv"
BIN_DIR="${HOME}/.local/bin"

if ! command -v python3 >/dev/null 2>&1; then
    echo "Error: python3 is not installed."
    exit 1
fi

if ! command -v ffmpeg >/dev/null 2>&1 || ! command -v ffprobe >/dev/null 2>&1; then
    echo "Warning: ffmpeg/ffprobe not found in PATH. Install ffmpeg before downloading media."
fi

python3 -m venv "${VENV_DIR}"
"${VENV_DIR}/bin/pip" install --upgrade pip
"${VENV_DIR}/bin/pip" install "${PROJECT_DIR}"

mkdir -p "${BIN_DIR}"
ln -sf "${VENV_DIR}/bin/jmf" "${BIN_DIR}/jmf"

echo "Installed jmf to ${BIN_DIR}/jmf"
case ":${PATH}:" in
    *":${BIN_DIR}:"*) ;;
    *) echo "Add ${BIN_DIR} to your PATH to run 'jmf' from anywhere." ;;
esac
