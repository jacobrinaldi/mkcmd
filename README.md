# mkcmd

**Turn your scripts into commands you can run from anywhere.**

`mkcmd` lets you create terminal commands from your own scripts, making it easier to run your projects without remembering long file paths.

## Features

- Turn scripts into terminal commands.
- Run commands from anywhere in your terminal.
- Simple installation.
- Support for multiple scripting languages (where implemented).

## Installation

### Install with the script (recommended)

The installer downloads the matching release binary and installs it to `/usr/local/bin`:

```bash
curl -fsSL https://raw.githubusercontent.com/jacobrinaldi/mkcmd/main/install.sh -o install.sh
chmod +x install.sh
./install.sh
```

The installer supports Linux and macOS on x86_64/amd64 and ARM64, including Linux under WSL. It requires `curl` and `sudo`; Go is not required.

### Install a release binary manually

Download the asset for your operating system and architecture from the [latest release](https://github.com/jacobrinaldi/mkcmd/releases/latest), then install it:

```bash
sudo install -m 755 ./mkcmd-linux-amd64 /usr/local/bin/mkcmd
```

Replace `mkcmd-linux-amd64` with the matching asset name. Release assets are named `mkcmd-<os>-<arch>`; the Windows asset is `mkcmd.exe-windows-amd64`.

## Verify Installation

Check that mkcmd is installed:

```bash
which mkcmd
```

Start mkcmd:

```bash
mkcmd
```

## Usage

Run:

```bash
mkcmd
```

Follow the interactive prompts to create a command from your script.

## Troubleshooting

### `curl: command not found`

Install curl:

**Ubuntu/Debian:**

```bash
sudo apt update
sudo apt install curl
```

**Fedora:**

```bash
sudo dnf install curl
```

**Arch Linux:**

```bash
sudo pacman -S curl
```

### `Permission denied`

Make sure the installer is executable and run it as your normal user; it uses `sudo` when installing:

```bash
chmod +x install.sh
./install.sh
```

### `mkcmd: command not found`

Check whether `/usr/local/bin` is in your PATH:

```bash
echo "$PATH"
```

If necessary, add it to your PATH:

```bash
export PATH="/usr/local/bin:$PATH"
```

### GitHub download errors

Confirm that the latest release includes the binary for your OS and architecture, and check your internet connection and GitHub access.

## Requirements

- Linux, macOS, or WSL
- `curl` and `sudo` for the install script

## Contributing

Contributions, bug reports, and suggestions are welcome!

Feel free to open an issue or submit a pull request.

## Language support

- Lua
- Python
- JavaScript
- Ruby
- Bash
