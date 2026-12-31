#!/usr/bin/env bash
set -euo pipefail

BINARY="mkcmd"
INSTALL_DIR="/usr/local/bin"

if ! command -v curl &>/dev/null; then
  echo "Error: curl is not installed." >&2
  exit 1
fi

ARCH=$(uname -m)
case "$ARCH" in
  x86_64)         ARCH="amd64" ;;
  aarch64|arm64)  ARCH="arm64" ;;
  *) echo "Unsupported arch: $ARCH" >&2; exit 1 ;;
esac

OS=$(uname -s | tr '[:upper:]' '[:lower:]')

echo "Downloading ${BINARY}..."
curl -fsSL \
  "https://github.com/jacobrinaldi/mkcmd/releases/latest/download/${BINARY}-${OS}-${ARCH}" \
  -o "/tmp/${BINARY}"

echo "Installing to ${INSTALL_DIR}/${BINARY}..."
sudo install -m 755 "/tmp/${BINARY}" "${INSTALL_DIR}/${BINARY}"
rm -f "/tmp/${BINARY}"

echo "Done! Run 'mkcmd' to get started."   