
#!/usr/bin/env bash
set -e

echo "Installing mkcmd..."

tmp_dir=$(mktemp -d)
trap 'rm -rf "$tmp_dir"' EXIT

curl -fsSL \
  https://raw.githubusercontent.com/jacobrinaldi/mkcmd/main/cmd.go \
  -o "$tmp_dir/cmd.go"

(cd "$tmp_dir" && go build -o "$tmp_dir/mkcmd" cmd.go)
sudo install -m 755 "$tmp_dir/mkcmd" /usr/local/bin/mkcmd

echo "mkcmd installed successfully!"
echo "Run 'mkcmd' to get started."
