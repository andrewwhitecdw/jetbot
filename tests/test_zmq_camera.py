from unittest.mock import patch

from jetbot.camera.zmq_camera import ZmqCamera


def test_zmq_camera_init_does_not_pass_self_to_super():
    """
    Regression test: ZmqCamera.__init__ used to invoke
    super().__init__(self, *args, **kwargs), which passes the instance
    as a positional argument to traitlets.HasTraits.__init__. That
    raises TypeError because HasTraits only accepts keyword trait
    arguments.
    """
    with patch.object(ZmqCamera, 'start') as mock_start, \
         patch.object(ZmqCamera, 'stop'), \
         patch('jetbot.camera.zmq_camera.atexit.register'):
        camera = ZmqCamera()
        mock_start.assert_called_once()
        assert camera.value.shape == (224, 224, 3)
        assert camera._running is False
