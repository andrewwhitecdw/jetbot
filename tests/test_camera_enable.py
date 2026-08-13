import pathlib
import re
import unittest


class TestCameraEnable(unittest.TestCase):
    def test_no_duplicate_privileged_flag(self):
        repo_root = pathlib.Path(__file__).resolve().parent.parent
        script = (repo_root / "docker" / "camera" / "enable.sh").read_text()
        matches = re.findall(r"--privileged", script)
        self.assertEqual(len(matches), 1, "docker run must contain exactly one --privileged flag")


if __name__ == "__main__":
