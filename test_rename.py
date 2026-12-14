import tempfile
import unittest
from pathlib import Path
from rename import apply, plan


class TestRename(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.source = self.folder / "été.PDF"
        self.source.write_bytes(b"sample")

    def test_filter(self):
        for name in (".hidden.pdf", "demo.txt", "Lot-test.pdf"):
            (self.folder / name).touch()
        (self.folder / "dir.pdf").mkdir()
        jobs = plan(self.folder, "Lot-", "pdf")
        self.assertEqual(len(jobs), 1)
        self.assertTrue(self.source.exists())
        apply(jobs)
        self.assertEqual((self.folder / "Lot-été.PDF").read_bytes(), b"sample")
        self.assertEqual(plan(self.folder, "Lot-", "pdf"), [])

    def test_collision(self):
        jobs = plan(self.folder, "A-", ".pdf")
        jobs[0][1].touch()
        with self.assertRaises(FileExistsError):
            apply(jobs)
        self.assertTrue(self.source.exists())
        with self.assertRaises(FileExistsError):
            plan(self.folder, "A-", "pdf")

    def test_prefix(self):
        with self.assertRaises(ValueError):
            plan(self.folder, "../", "pdf")
