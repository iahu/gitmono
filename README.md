# mgit

Zero-config cross-directory multi-git CLI and Zsh completion for managing multiple Git repositories (and `git worktree`s) under a workspace directory like `~/Developer`.

## Features

- **Zero-config auto-discovery**: Drop an empty `.mgit` file in your workspace root (`mgit init`).
- **Worktree-aware**: Automatically discovers linked worktrees via `git worktree list`, groups them under their parent repo with `↳`, and shortens long paths.
- **Native Zsh Tab completion**:
  - `mgit <Tab>` completes discovered repos, `@worktree`s, and built-in commands (works with Oh My Zsh fuzzy/substring matching).
  - `mgit <repo> <Tab>` delegates directly to Zsh's native `_git` completion with `-C <repo_path>` (completing branches, files, tags, and git subcommands).
- **Cross-directory**: Works from anywhere (walks up for `.mgit`, falling back to `$MGIT_ROOT` or `~/Developer/.mgit`).
- **Optional whitelist/blacklist**: Filter repos in `.mgit` without external dependencies.

## Requirements

- Python 3.9+
- Git
- Zsh (Oh My Zsh optional, plain Zsh supported)

## Installation

```bash
git clone https://github.com/iahu/mgit.git ~/Developer/mgit
cd ~/Developer/mgit
./install.sh
```

Add `mgit` to `plugins=(... mgit)` in `~/.zshrc`, then reload your shell:

```bash
exec zsh
```

Initialize your workspace root (for example `~/Developer`):

```bash
cd ~/Developer
mgit init
```

## Usage

```bash
mgit ls                         # List discovered repos & grouped worktrees
mgit st [-d|--dirty]            # Parallel status overview (optionally dirty only)
mgit <repo> [git-args...]       # Run git in <repo> (default: status -sb)
mgit <repo> checkout <Tab>      # Tab-complete branches of <repo>
mgit all [git-args...]          # Run git across all discovered repos
mgit cd [repo|-]                # Jump to <repo>, workspace root, or previous dir
mgit run <repo|all> <cmd...>    # Run any shell command in <repo> or all repos
mgit wt ls [repo]               # List worktrees
mgit wt add <repo> <br> [--cd]  # Create worktree under <repo>.worktrees/
mgit wt rm [-f] [-D] <@wt>      # Remove worktree (and optionally branch)
mgit wt prune [repo]            # Prune stale worktree metadata
mgit open <repo> [mr|ci|file]   # Open repo, MR/PR, CI pipelines, or file[:line]
```

## Optional `.mgit` Configuration

An empty `.mgit` file enables default discovery (`depth=1`, `worktrees=true`). You can optionally add rules:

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
