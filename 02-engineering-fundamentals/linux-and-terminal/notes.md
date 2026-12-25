# Supplementary notes

[Back to Linux](README.md)

## Environment variables and PATH

An environment variable is a named value passed to child processes. Use printenv to inspect exported variables, export to set one for the current shell, and echo "$PATH" to inspect the directories searched for executables. Do not put secrets into committed shell configuration. Bash and Zsh use different startup files; do not edit them blindly.

## Package management

Ubuntu uses APT; apt search and apt show inspect packages, while installation and updates may require administrator privileges. macOS commonly uses the optional Homebrew package manager. Package managers track versions and dependencies. Learn to inspect packages before installing them.

## SSH

SSH provides encrypted remote shell access. Understand hostnames, usernames, ports, host fingerprints and key-based authentication. The general command is ssh user@host. Only connect to an authorized server, verify the host identity and keep your private key private. If you have no authorized test server, study the command and defer the connection exercise.

## Services and logs

On systemd-based Linux, systemctl status SERVICE shows service state and journalctl -u SERVICE shows its logs when permissions allow. On macOS, launchd and the log command serve related purposes. Do not stop or restart unfamiliar system services for practice.

## Monitoring

Use ps and top to inspect processes and df -h for disk usage. Linux free -h reports memory; macOS uses vm_stat or Activity Monitor. A single snapshot is not a complete performance diagnosis. Learn to identify resource consumption before making changes.
