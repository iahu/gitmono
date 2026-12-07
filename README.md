# gits

Zero-config cross-directory multi-git CLI and Zsh completion for managing multiple Git repositories (and `git worktree`s) under a workspace directory like `~/Developer`.

## Features

- **Zero-config auto-discovery**: Drop an empty `.gits` file in your workspace root (`gits init`).
- **Worktree-aware**: Automatically discovers linked worktrees via `git worktree list`, groups them under their parent repo with `↳`, and shortens long paths.
- **Native Zsh Tab completion**:
  - `gits <Tab>` completes discovered repos, `@worktree`s, and built-in commands (works with Oh My Zsh fuzzy/substring matching).
  - `gits <repo> <Tab>` delegates directly to Zsh's native `_git` completion with `-C <repo_path>` (completing branches, files, tags, and git subcommands).
- **Cross-directory**: Works from anywhere (walks up for `.gits`, falling back to `$GITS_ROOT` or `~/Developer/.gits`).
- **Optional whitelist/blacklist**: Filter repos in `.gits` without external dependencies.

## Requirements

- Python 3.9+
- Git
- Zsh (Oh My Zsh optional, plain Zsh supported)

## Installation

```bash
git clone https://github.com/iahu/gits.git ~/Developer/gits
cd ~/Developer/gits
./install.sh
```

Add `gits` to `plugins=(... gits)` in `~/.zshrc`, then reload your shell:

```bash
exec zsh
```

Initialize your workspace root (for example `~/Developer`):

```bash
cd ~/Developer
gits init
```

## Usage

```bash
gits ls                         # List discovered repos & grouped worktrees
gits st [-d|--dirty]            # Parallel status overview (optionally dirty only)
gits <repo> [git-args...]       # Run git in <repo> (default: status -sb)
gits <repo> checkout <Tab>      # Tab-complete branches of <repo>
gits all [git-args...]          # Run git across all discovered repos
gits cd [repo|-]                # Jump to <repo>, workspace root, or previous dir
gits run <repo|all> <cmd...>    # Run any shell command in <repo> or all repos
gits wt ls [repo]               # List worktrees
gits wt add <repo> <br> [--cd]  # Create worktree under <repo>.worktrees/
gits wt rm [-f] [-D] <@wt>      # Remove worktree (and optionally branch)
gits wt prune [repo]            # Prune stale worktree metadata
gits open <repo> [mr|ci|file]   # Open repo, MR/PR, CI pipelines, or file[:line]
```

## Optional `.gits` Configuration

An empty `.gits` file enables default discovery (`depth=1`, `worktrees=true`). You can optionally add rules:

```ini
# Scan depth for main repositories (default: 1)
depth=1

# Auto-discover linked git worktrees (default: true)
worktrees=true

# Whitelist (glob on repo name or relative path)
# +truth-*
# include=forma

# Blacklist (glob on repo name or relative path)
# -*.worktrees
# exclude=legacy-*
```

## Uninstall

```bash
./uninstall.sh
```
