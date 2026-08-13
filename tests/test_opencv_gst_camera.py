import unittest
from unittest.mock import patch
import numpy as np

from jetbot.camera.opencv_gst_camera import OpenCvGstCamera


class TestOpenCvGstCamera(unittest.TestCase):
    @patch('jetbot.camera.opencv_gst_camera.cv2.VideoCapture')
    def test_init_forwards_kwargs_to_has_traits(self, mock_cap):
        mock_cap.return_value.isOpened.return_value = True
        mock_cap.return_value.read.side_effect = [
            (True, np.zeros((224, 224, 3), dtype=np.uint8)),
            (False, None),
        ]

        camera = OpenCvGstCamera(width=300)

        self.assertEqual(camera.width, 300)
        camera.stop()


