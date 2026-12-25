# Setup and study instructions

[Back to Linux](README.md)

## Setup

- Ubuntu: open Terminal. macOS: open Terminal; Bash can be launched by typing bash. Windows: use an existing WSL Linux distribution.
- Check your environment with uname -s, echo "$SHELL" and bash --version.
- Create a dedicated sandbox using mkdir -p "$HOME/fde-linux-practice" and enter it with cd "$HOME/fde-linux-practice". Use only synthetic files in this folder.
- Ubuntu and macOS commands are not always identical. In particular, package managers, service management, process flags and CPU/memory reporting differ. Learn Ubuntu-specific tools using Ubuntu or a Linux VM.

## Study method

Watch one section at a time; pause and reproduce the commands. Try a new example without looking at the video. Use man, help for shell builtins and command --help where supported. Record what each command does and why it is useful.

## Safety

Never experiment on important photos, system folders, mounted drives or production machines. Check pwd and ls before moving or deleting files. Avoid sudo unless the operation is understood and necessary. Do not run arbitrary downloaded scripts, recursive deletion or permission changes against your home directory or system files. Never commit secrets or private keys.

## Deliverables

Your own command cheat sheet, completed practice exercises and a working, documented Bash project. No generated solutions or AI autocomplete during practice.
