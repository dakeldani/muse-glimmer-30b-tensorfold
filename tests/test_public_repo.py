"""Top-level public repository validation, legal files, README C13, and hygiene tests."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from recipe_kit import cli, results
from tensorfold_testkit import receipt

REPO_ROOT = Path(__file__).resolve().parents[1]
RECIPE_DIR = REPO_ROOT / "recipes" / "muse-glimmer-nvfp4"


class PublicRepoTests(unittest.TestCase):
    def test_required_public_files_present(self) -> None:
        for rel in (
            "README.md",
            "LICENSE",
            "MODEL_LICENSE.md",
            "NOTICE",
            ".gitignore",
            ".check-public.allow",
            "Makefile",
            "scripts/check-public.sh",
            "scripts/check_secrets.py",
            "scripts/safe_exec.py",
            "receipts/README.md",
            "recipes/muse-glimmer-nvfp4/recipe.toml",
            "recipes/muse-glimmer-nvfp4/patches/README.md",
        ):
            path = REPO_ROOT / rel
            self.assertTrue(path.is_file(), f"Missing required public file: {rel}")
            self.assertGreater(path.stat().st_size, 0, f"Empty required public file: {rel}")

    def test_readmes_pass_c13_roofline_check(self) -> None:
        for path in (REPO_ROOT / "README.md", RECIPE_DIR / "README.md"):
            self.assertIsNone(results.check_readme_roofline(path), f"C13 failed on {path}")

    def test_check_secrets_clean(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "check_secrets.py"), str(REPO_ROOT / "README.md")],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_check_public_script_clean(self) -> None:
        proc = subprocess.run(
            ["bash", str(REPO_ROOT / "scripts" / "check-public.sh")],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_recipe_betterbench_mock_runs_clean(self) -> None:
        for hw_name in ("gb10x1", "r9700x1"):
            with self.subTest(hardware=hw_name), tempfile.TemporaryDirectory() as tmp:
                out_dir = Path(tmp) / f"bb-{hw_name}"
                rc = cli.main(
                    [
                        "betterbench",
                        "--recipe",
                        str(RECIPE_DIR),
                        "--hardware",
                        hw_name,
                        "--kit-dev",
                        "--mock",
                        "--out",
                        str(out_dir),
                    ]
                )
                self.assertEqual(rc, 0)
                rec = receipt.verify(out_dir / "receipt.json")
                self.assertEqual(rec["kind"], "betterbench")
                self.assertTrue(rec["mock"])
                self.assertEqual(rec["config"]["max_model_len"], 131072)


if __name__ == "__main__":
    unittest.main()
