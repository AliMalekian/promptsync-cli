import tempfile
import unittest
from pathlib import Path

import promptsync


class TestPromptSync(unittest.TestCase):
    def test_init_sync_status_and_backup(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            src = promptsync.init_source(root)
            self.assertTrue(src.is_file())

            st_before = promptsync.check_status(root)
            self.assertTrue(all(v == "MISSING" for v in st_before.values()))

            changed = promptsync.sync_targets(root)
            self.assertEqual(len(changed), len(promptsync.TARGETS))

            st_after = promptsync.check_status(root)
            self.assertTrue(all(v == "IN_SYNC" for v in st_after.values()))

            # Modify source and verify backup created on re-sync
            src.write_text("# Updated Rules\n- Use tests.\n", encoding="utf-8")
            self.assertEqual(promptsync.check_status(root)["CLAUDE.md"], "OUTDATED")
            d = promptsync.diff_targets(root)
            self.assertIn("Updated Rules", d)
            promptsync.sync_targets(root, backup=True)
            self.assertTrue((root / ".promptsync-backups").exists())
            self.assertTrue(all(v == "IN_SYNC" for v in promptsync.check_status(root).values()))


if __name__ == "__main__":
    unittest.main()
