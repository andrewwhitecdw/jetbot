import os
import tempfile
import unittest

from jetbot.utils.create_jupyter_service import get_jupyter_service


class TestGetJupyterService(unittest.TestCase):
    def test_valid_directory(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            service = get_jupyter_service(tmpdir)
            self.assertIn('[Unit]', service)
            self.assertIn('WorkingDirectory=%s' % tmpdir, service)

    def test_missing_directory(self):
        missing = os.path.join(tempfile.gettempdir(), 'nonexistent_jetbot_dir')
        self.assertFalse(os.path.isdir(missing))
        with self.assertRaises(NotADirectoryError):
            get_jupyter_service(missing)


if __name__ == '__main__':
