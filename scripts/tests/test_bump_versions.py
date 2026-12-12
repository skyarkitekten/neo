import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


spec = importlib.util.spec_from_file_location(
    "bump_versions", Path(__file__).resolve().parents[1] / "bump-versions.py"
)
bump_versions = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bump_versions)


class VersionBumpTests(unittest.TestCase):
    def test_marketplace_uses_highest_plugin_change_level(self):
        for rank, expected in ((1, "2.2.2"), (2, "2.3.0"), (3, "3.0.0")):
            with self.subTest(rank=rank), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                marketplace = root / "marketplace.json"
                manifest = root / "plugins/neo-core/plugin.json"
                manifest.parent.mkdir(parents=True)
                manifest.write_text(json.dumps({"version": "2.4.0"}))
                marketplace.write_text(json.dumps({
                    "name": "neo",
                    "metadata": {"version": "2.2.1"},
                    "plugins": [{
                        "name": "neo-core",
                        "source": "plugins/neo-core",
                        "version": "2.4.0",
                    }],
                }))
                with (
                    patch.object(bump_versions, "ROOT", root),
                    patch.object(bump_versions, "MARKETPLACE", marketplace),
                    patch.object(bump_versions, "existed_at", return_value=True),
                    patch.object(
                        bump_versions, "level",
                        side_effect=lambda base, head, path: rank if path == "plugins" else 1,
                    ),
                    patch.object(bump_versions.sys, "argv", ["bump-versions.py", "base", "head"]),
                    contextlib.redirect_stdout(io.StringIO()) as output,
                ):
                    bump_versions.main()
                market = json.loads(marketplace.read_text())
                self.assertEqual(market["metadata"]["version"], expected)
                self.assertEqual(market["plugins"][0]["version"], "2.4.1")
                self.assertEqual(json.loads(manifest.read_text())["version"], "2.4.1")
                self.assertIn(f"neo 2.2.1 -> {expected}", output.getvalue())

    def test_new_or_removed_plugin_still_bumps_marketplace(self):
        for plugins in (
            [{"name": "neo-new", "source": "plugins/neo-new", "version": "1.0.0"}],
            [],
        ):
            with self.subTest(plugins=plugins), tempfile.TemporaryDirectory() as directory:
                marketplace = Path(directory) / "marketplace.json"
                marketplace.write_text(json.dumps({
                    "name": "neo", "metadata": {"version": "2.2.1"}, "plugins": plugins,
                }))
                with (
                    patch.object(bump_versions, "MARKETPLACE", marketplace),
                    patch.object(bump_versions, "existed_at", return_value=False),
                    patch.object(bump_versions, "level", return_value=2),
                    patch.object(bump_versions.sys, "argv", ["bump-versions.py", "base", "head"]),
                    contextlib.redirect_stdout(io.StringIO()),
                ):
                    bump_versions.main()
                market = json.loads(marketplace.read_text())
                self.assertEqual(market["metadata"]["version"], "2.3.0")
                self.assertEqual(market["plugins"], plugins)

    def test_release_only_changes_do_not_bump(self):
        with patch.object(bump_versions, "git", return_value="chore(release): bump plugin versions\x1e"):
            self.assertEqual(bump_versions.level("base", "head", "plugins"), 0)

        with tempfile.TemporaryDirectory() as directory:
            marketplace = Path(directory) / "marketplace.json"
            original = '{"name": "neo", "metadata": {"version": "2.2.1"}, "plugins": []}'
            marketplace.write_text(original)
            with (
                patch.object(bump_versions, "MARKETPLACE", marketplace),
                patch.object(bump_versions, "level", return_value=0),
                patch.object(bump_versions.sys, "argv", ["bump-versions.py", "base", "head"]),
                contextlib.redirect_stdout(io.StringIO()) as output,
            ):
                bump_versions.main()
            self.assertEqual(marketplace.read_text(), original)
            self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
