import sys
import unittest
from unittest.mock import Mock


# Mock GStreamer dependencies before importing the module under test, so the
# test runs in environments without GStreamer installed.
sys.modules['gi'] = Mock()
sys.modules['gi.repository'] = Mock()
sys.modules['gi.repository.GObject'] = Mock()
sys.modules['gi.repository.Gst'] = Mock()


class TestGstCamera(unittest.TestCase):

    def test_on_new_sample_uses_extract_dup_without_map_unmap(self):
        from scripts.zmq_camera_publisher import GstCamera

        # Bypass __init__ (which builds a real GStreamer pipeline) and create a
        # minimal instance with only the callback registry.
        camera = GstCamera.__new__(GstCamera)
        camera._on_image_callbacks = set()

        mock_buf = Mock()
        mock_buf.get_size.return_value = 224 * 224 * 3
        mock_buf.extract_dup.return_value = b'\x00' * (224 * 224 * 3)

        mock_struct = Mock()
        mock_struct.get_value.side_effect = lambda name: 224 if name in ('width', 'height') else None

        mock_caps = Mock()
        mock_caps.get_structure.return_value = mock_struct

        mock_sample = Mock()
        mock_sample.get_buffer.return_value = mock_buf
        mock_sample.get_caps.return_value = mock_caps

        received = []

        def callback(image):
            received.append(image)

        camera.on_image(callback)

        result = camera._on_new_sample(Mock())

        # The implementation must copy the buffer with extract_dup.
        mock_buf.extract_dup.assert_called_once_with(0, mock_buf.get_size())
        # Mapping is redundant when extract_dup is used and must not happen.
        mock_buf.map.assert_not_called()
        mock_buf.unmap.assert_not_called()
        # Callbacks should still receive a correctly shaped image.
        self.assertEqual(len(received), 1)
        self.assertEqual(received[0].shape, (224, 224, 3))
        self.assertEqual(result, sys.modules['gi.repository.Gst'].FlowReturn.OK)
