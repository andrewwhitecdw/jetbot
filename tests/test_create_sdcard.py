import pathlib
import unittest


class TestCreateSdcardScript(unittest.TestCase):
    def test_libssl_install_uses_non_interactive_flag(self):
        script = pathlib.Path(__file__).parent.parent / "scripts" / "create-sdcard-image-from-scratch.sh"
        self.assertIn("sudo apt-get install -y libssl1.0-dev", script.read_text())


if __name__ == "__main__":
