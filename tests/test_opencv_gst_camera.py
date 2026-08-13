import os
import unittest


class TestOpenCvGstCameraThreadApi(unittest.TestCase):

    def test_start_uses_is_alive_not_isAlive(self):
        module_path = os.path.join(
            os.path.dirname(__file__),
            '..',
            'jetbot',
            'camera',
            'opencv_gst_camera.py',
        )
        with open(module_path) as f:
            source = f.read()

        self.assertIn('self.thread.is_alive()', source)
        self.assertNotIn('self.thread.isAlive()', source)


