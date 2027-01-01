
# mkcmd

**Turn your scripts into commands you can run from anywhere.**

`mkcmd` lets you create terminal commands from your own scripts, making it easier to run your projects without remembering long file paths.

## Features

- Turn scripts into terminal commands.
- Run commands from anywhere in your terminal.
- Simple installation.
- Support for multiple scripting languages (where implemented).

## Installation

### Linux

#### Option 1: Install using the installation script (recommended)

Clone the repository:

```bash
git clone https://github.com/jacobrinaldi/mkcmd.git
cd mkcmd
```

Make the installer executable:

```bash
chmod +x install.sh
```

Run the installer:

```bash
./install.sh
```

The installer downloads `cmd.go`, builds it with Go, and installs the `mkcmd` executable into `/usr/local/bin`.

Go, curl, and sudo privileges are required. You will be asked for your sudo password during installation.

#### Option 2: Manual installation

If the installation script doesn't work, install manually:

```bash
curl -fL https://raw.githubusercontent.com/jacobrinaldi/mkcmd/main/cmd.go -o /tmp/cmd.go
go build -o /tmp/mkcmd /tmp/cmd.go
sudo install -m 755 /tmp/mkcmd /usr/local/bin/mkcmd
rm /tmp/cmd.go /tmp/mkcmd
```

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
mkcmd <full path (ex, Downloads/main.py)> <command name>
```

## Troubleshooting

### `curl: command not found` or `go: command not found`

Install curl and Go:

**Ubuntu/Debian:**

```bash
sudo apt update
sudo apt install curl golang-go
```

**Fedora:**

```bash
sudo dnf install curl golang
```

**Arch Linux:**

```bash
sudo pacman -S curl go
```

### `Permission denied`

Make sure you run the installer with:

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

Test the download:

```bash
curl -fL https://raw.githubusercontent.com/jacobrinaldi/mkcmd/main/cmd.go -o /tmp/cmd.go
```

If this fails, check your internet connection and GitHub access.

## Requirements

- Linux, Mac or WSL
- Go and curl (for installation)
- git (for install via git clone)
- sudo privileges (for system-wide installation)

## Contributing

Contributions, bug reports, and suggestions are welcome!

Feel free to open an issue or submit a pull request.

## Language support

- due to the rewrite *hopefully* all langauges that are **interpreted** work i will most likely be adding back go support

## License
MIT

