# gitmono

Zero-config cross-directory multi-git CLI (`gitmono`, alias `gitm`) and Zsh completion for managing multiple Git repositories (and `git worktree`s) under a workspace directory like `~/Developer`.

## Features

- **Zero-config auto-discovery**: Drop an empty `.gitmono` file in your workspace root (`gitmono init`).
- **Worktree-aware**: Automatically discovers linked worktrees via `git worktree list`, groups them under their parent repo with `↳`, and shortens long paths.
- **Native Zsh Tab completion**:
  - `gitmono <Tab>` completes discovered repos, `@worktree`s, and built-in commands (works with Oh My Zsh fuzzy/substring matching).
  - `gitmono <repo> <Tab>` delegates directly to Zsh's native `_git` completion with `-C <repo_path>` (completing branches, files, tags, and git subcommands).
- **Cross-directory**: Works from anywhere (walks up for `.gitmono`, falling back to `$GITMONO_ROOT` or `~/Developer/.gitmono`).
- **Optional whitelist/blacklist**: Filter repos in `.gitmono` without external dependencies.

## Requirements

- Python 3.9+
- Git
- Zsh (Oh My Zsh optional, plain Zsh supported)

## Installation

```bash
git clone https://github.com/iahu/gitmono.git ~/Developer/gitmono
cd ~/Developer/gitmono
./install.sh
```

Add `gitmono` to `plugins=(... gitmono)` in `~/.zshrc`, then reload your shell:

```bash
exec zsh
```

Initialize your workspace root (for example `~/Developer`):

```bash
cd ~/Developer
gitmono init
```

## Usage

```bash
gitmono ls                         # List discovered repos & grouped worktrees
gitmono st [-d|--dirty]            # Parallel status overview (optionally dirty only)
gitmono <repo> [git-args...]       # Run git in <repo> (default: status -sb)
gitmono <repo> checkout <Tab>      # Tab-complete branches of <repo>
gitmono all [git-args...]          # Run git across all discovered repos
gitmono cd [repo|-]                # Jump to <repo>, workspace root, or previous dir
gitmono run <repo|all> <cmd...>    # Run any shell command in <repo> or all repos
gitmono wt ls [repo]               # List worktrees
gitmono wt add <repo> <br> [--cd]  # Create worktree under <repo>.worktrees/
gitmono wt rm [-f] [-D] <@wt>      # Remove worktree (and optionally branch)
gitmono wt prune [repo]            # Prune stale worktree metadata
gitmono open <repo> [mr|ci|file]   # Open repo, MR/PR, CI pipelines, or file[:line]
```

## Optional `.gitmono` Configuration

An empty `.gitmono` file enables default discovery (`depth=1`, `worktrees=true`). You can optionally add rules:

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
