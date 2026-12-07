import importlib.machinery
import importlib.util
import io
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

BIN_PATH = Path(__file__).resolve().parent.parent / "bin" / "gitmono"


def _load_gitmono():
    loader = importlib.machinery.SourceFileLoader("gitmono", str(BIN_PATH))
    spec = importlib.util.spec_from_loader("gitmono", loader)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gitmono"] = mod
    loader.exec_module(mod)
    return mod


gitmono = _load_gitmono()


def _git(cwd: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(cwd), *args], check=True, capture_output=True, text=True)


class TestConfigAndMatching(unittest.TestCase):
    def test_parse_config_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            marker = Path(tmp) / ".gitmono"
            marker.write_text("", encoding="utf-8")
            cfg = gitmono.parse_config(marker)
            self.assertEqual(cfg.depth, 1)
            self.assertTrue(cfg.worktrees)
            self.assertEqual(cfg.includes, [])
            self.assertEqual(cfg.excludes, [])

    def test_parse_config_rules(self):
        with tempfile.TemporaryDirectory() as tmp:
            marker = Path(tmp) / ".gitmono"
            marker.write_text(
                "# comment\n"
                "depth=2\n"
                "worktrees=false\n"
                "+truth-*\n"
                "include=forma\n"
                "-*.worktrees\n"
                "!legacy\n"
                "exclude=tmp-*\n",
                encoding="utf-8",
            )
            cfg = gitmono.parse_config(marker)
            self.assertEqual(cfg.depth, 2)
            self.assertFalse(cfg.worktrees)
            self.assertEqual(cfg.includes, ["truth-*", "forma"])
            self.assertEqual(cfg.excludes, ["*.worktrees", "legacy", "tmp-*"])

    def test_matches_any_segments(self):
        self.assertTrue(gitmono._matches_any("forma", "forma", ["forma"]))
        self.assertTrue(
            gitmono._matches_any(
                "wt",
                "app.worktrees/feat-x/worktree-123",
                ["*.worktrees"],
            )
        )
        self.assertFalse(gitmono._matches_any("truth-base", "truth-base", ["forma"]))


class TestRemoteUrlParsing(unittest.TestCase):
    def test_github_urls(self):
        self.assertEqual(
            gitmono._parse_remote_web_url("https://github.com/iahu/gitmono.git"),
            ("github", "https://github.com/iahu/gitmono"),
        )
        self.assertEqual(
            gitmono._parse_remote_web_url("git@github.com:iahu/gitmono.git"),
            ("github", "https://github.com/iahu/gitmono"),
        )

    def test_gitlab_ssh_with_port(self):
        self.assertEqual(
            gitmono._parse_remote_web_url("ssh://git@gitlab.truth-ai.com.cn:30022/platform/truth-base.git"),
            ("gitlab", "https://gitlab.truth-ai.com.cn/platform/truth-base"),
        )


class TestDiscoveryAndOpen(unittest.TestCase):
    def test_discover_repos_and_worktrees(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".gitmono").write_text("", encoding="utf-8")

            repo = root / "alpha"
            repo.mkdir()
            _git(repo, "init", "-b", "main")
            _git(repo, "config", "user.name", "Test")
            _git(repo, "config", "user.email", "test@example.com")
            (repo / "README.md").write_text("hi\n", encoding="utf-8")
            _git(repo, "add", ".")
            _git(repo, "commit", "-m", "init")

            wt_dir = root / "alpha.worktrees" / "feat-demo"
            wt_dir.parent.mkdir(parents=True)
            _git(repo, "worktree", "add", "-b", "feat/demo", str(wt_dir))

            cfg = gitmono.parse_config(root / ".gitmono")
            all_repos = gitmono.discover_repos(root, cfg, include_worktrees=True)
            self.assertEqual([r.name for r in all_repos], ["alpha", "@feat-demo"])

            main_only = gitmono.discover_repos(root, cfg, include_worktrees=False)
            self.assertEqual([r.name for r in main_only], ["alpha"])

    def test_open_file_fallback_to_remote_default_branch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = root / "demo"
            repo.mkdir()
            _git(repo, "init", "-b", "main")
            _git(repo, "config", "user.name", "Test")
            _git(repo, "config", "user.email", "test@example.com")
            (repo / "app.py").write_text("print(1)\n", encoding="utf-8")
            _git(repo, "add", ".")
            _git(repo, "commit", "-m", "init")
            _git(repo, "remote", "add", "origin", "https://github.com/iahu/demo.git")
            # Simulate pushed origin/main and an unpushed local branch
            _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
            _git(repo, "checkout", "-b", "local-only")

            r = gitmono.Repo(name="demo", rel_path="demo", abs_path=repo)
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                rc = gitmono.cmd_open([r], ["demo", "app.py:1", "-p"])
            self.assertEqual(rc, 0)
            self.assertEqual(out.getvalue().strip(), "https://github.com/iahu/demo/blob/main/app.py#L1")
            self.assertIn("not on 'origin', using 'main'", err.getvalue())

    def test_open_remote_selection_and_fallback(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = root / "demo"
            repo.mkdir()
            _git(repo, "init", "-b", "main")
            _git(repo, "remote", "add", "upstream", "https://github.com/org/demo.git")

            r = gitmono.Repo(name="demo", rel_path="demo", abs_path=repo)
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                rc = gitmono.cmd_open([r], ["demo", "-p"])
            self.assertEqual(rc, 0)
            self.assertEqual(out.getvalue().strip(), "https://github.com/org/demo")

            _git(repo, "remote", "add", "mirror", "https://gitlab.example.com/team/demo.git")
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                rc = gitmono.cmd_open([r], ["demo", "-p"])
            self.assertEqual(rc, 1)
            self.assertIn("multiple remotes", err.getvalue())
            self.assertIn("upstream", err.getvalue())
            self.assertIn("mirror", err.getvalue())

            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                rc = gitmono.cmd_open([r], ["demo", "-r", "mirror", "-p"])
            self.assertEqual(rc, 0)
            self.assertEqual(out.getvalue().strip(), "https://gitlab.example.com/team/demo")


if __name__ == "__main__":
    unittest.main()
