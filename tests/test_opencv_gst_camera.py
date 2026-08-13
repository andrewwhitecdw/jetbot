import unittest
from unittest.mock import patch, MagicMock
import numpy as np

from jetbot.camera.opencv_gst_camera import OpenCvGstCamera


class TestOpenCvGstCamera(unittest.TestCase):
    @patch('jetbot.camera.opencv_gst_camera.cv2.VideoCapture')
    def test_init_with_config_kwargs(self, mock_video_capture):
        mock_cap = MagicMock()
        mock_cap.isOpened.return_value = True
        mock_cap.read.side_effect = [
            (True, np.zeros((200, 300, 3), dtype=np.uint8)),
            (False, None),
        ]
        mock_video_capture.return_value = mock_cap

        camera = OpenCvGstCamera(width=300, height=200)

        self.assertEqual(camera.width, 300)
        self.assertEqual(camera.height, 200)
        camera.stop()

