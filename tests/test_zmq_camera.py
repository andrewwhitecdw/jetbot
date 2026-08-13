import unittest
from unittest.mock import patch

from jetbot.camera.zmq_camera import ZmqCamera


class TestZmqCamera(unittest.TestCase):
    def test_init_does_not_pass_self_to_super(self):
        """ZmqCamera should instantiate without TypeError from extra self arg."""
        with patch.object(ZmqCamera, 'start'):
            camera = ZmqCamera()
            self.assertIsInstance(camera, ZmqCamera)
