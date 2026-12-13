"""Run with python3 .github/test_submission.py from the repository root."""

import io
import unittest
import zipfile

from check_submission import check_archive, check_path


class SubmissionTest(unittest.TestCase):
    def test_new_event(self):
        for track in ("arcade-track", "robocar-track"):
            folder = f"new-event/{track}"
            self.assertEqual(check_path(f"{folder}/alice-git.zip", "Alice-Git"), f"{folder}/.open")

    def test_wrong_path(self):
        for path in ("day/alice.zip", "day/arcade-track/bob.zip", "day/other-track/alice.zip"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                check_path(path, "Alice")

    def test_manifest(self):
        def archive(path, data):
            buffer = io.BytesIO()
            with zipfile.ZipFile(buffer, "w") as zipped:
                zipped.writestr(path, data)
            return buffer.getvalue()

        check_archive(archive("app.yaml", "name: Pixel Rally"))
        for data in (b"not a zip", archive("app/app.yaml", "name: Pixel Rally"), archive("app.yaml", "")):
            with self.assertRaises(ValueError):
                check_archive(data)


if __name__ == "__main__":
    unittest.main()
