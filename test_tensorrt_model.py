import sys
import types

import pytest


# Provide lightweight stubs so the tests can run without a real TensorRT/Torch install.
_trt_stub = types.ModuleType('tensorrt')


class _TensorLocation:
    DEVICE = object()
    HOST = object()


_trt_stub.TensorLocation = _TensorLocation
_trt_stub.Logger = type('Logger', (), {})
_trt_stub.Runtime = type('Runtime', (), {})
_trt_stub.int8 = 0
_trt_stub.int32 = 1
_trt_stub.float16 = 2
_trt_stub.float32 = 3
sys.modules['tensorrt'] = _trt_stub


_torch_stub = types.ModuleType('torch')


class _device:
    def __init__(self, type_):
        self.type = type_


_torch_stub.device = _device
_torch_stub.int8 = 'int8'
_torch_stub.int32 = 'int32'
_torch_stub.float16 = 'float16'
_torch_stub.float32 = 'float32'
sys.modules['torch'] = _torch_stub


from jetbot.tensorrt_model import torch_device_to_trt, torch_device_from_trt


def test_torch_device_to_trt_raises_for_unsupported():
    with pytest.raises(TypeError):
        torch_device_to_trt(_device('unsupported'))
