#!/usr/bin/env bash
set -euo pipefail

echo "Installing mkcmd..."

if ! command -v go &>/dev/null; then
  echo "Error: Go is not installed. Install it from https://go.dev/dl/" >&2
  exit 1
fi

tmp_dir=$(mktemp -d)
trap 'rm -rf "$tmp_dir"' EXIT

curl -fsSL \
  https://raw.githubusercontent.com/jacobrinaldi/mkcmd/main/cmd.go \
  -o "$tmp_dir/cmd.go"

(cd "$tmp_dir" && \
  go mod init mkcmd && \
  go mod tidy && \
  go build -o "$tmp_dir/mkcmd" .)

sudo install -m 755 "$tmp_dir/mkcmd" /usr/local/bin/mkcmd

echo "mkcmd installed successfully!"
echo "Run 'mkcmd' to get started."   