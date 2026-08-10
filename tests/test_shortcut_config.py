#!/usr/bin/env python3
"""Regression tests for the layout-independent shortcut configuration."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import shortcut_config  # noqa: E402


class ManagedBlockTests(unittest.TestCase):
    def test_binds_the_physical_key_above_tab(self) -> None:
        content = shortcut_config.install_content("{}\n", Path("/tmp/cosmic-cycle-app"))

        self.assertEqual(content.count("keycode: 49"), 2)
        self.assertNotIn('key: "grave"', content)

    def test_rejects_existing_binding_for_the_physical_key_above_tab(self) -> None:
        content = '''{
    (modifiers: [Alt], keycode: 49): Spawn("/existing-command"),
}
'''

        with self.assertRaisesRegex(ValueError, "key above Tab"):
            shortcut_config.install_content(content, Path("/tmp/cosmic-cycle-app"))

    def test_reinstall_replaces_a_previous_managed_grave_binding(self) -> None:
        previous = '''{
    // cosmic-cycle-app: begin
    (modifiers: [Alt], key: "grave"): Spawn("/tmp/cosmic-cycle-app"),
    (modifiers: [Alt, Shift], key: "grave"): Spawn("/tmp/cosmic-cycle-app --reverse"),
    // cosmic-cycle-app: end
}
'''

        updated = shortcut_config.install_content(
            previous, Path("/tmp/cosmic-cycle-app")
        )

        self.assertEqual(updated.count("keycode: 49"), 2)
        self.assertNotIn('key: "grave"', updated)
        self.assertEqual(updated.count(shortcut_config.BEGIN_MARKER), 1)


if __name__ == "__main__":
    unittest.main()
