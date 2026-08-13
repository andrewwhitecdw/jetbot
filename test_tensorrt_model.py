import unittest
from unittest.mock import patch, MagicMock, mock_open

import jetbot.tensorrt_model as model_module


class TestTRTModelDestroy(unittest.TestCase):
    def test_destroy_order(self):
        mock_logger = MagicMock()
        mock_runtime = MagicMock()
        mock_engine = MagicMock()
        mock_context = MagicMock()

        mock_runtime.deserialize_cuda_engine.return_value = mock_engine
        mock_engine.create_execution_context.return_value = mock_context

        order = []

        def record(name):
            def side_effect(*args, **kwargs):
                order.append(name)
            return side_effect

        mock_context.destroy.side_effect = record('context')
        mock_engine.destroy.side_effect = record('engine')
        mock_runtime.destroy.side_effect = record('runtime')
        mock_logger.destroy.side_effect = record('logger')

        with patch.object(model_module.trt, 'Logger', return_value=mock_logger), \
             patch.object(model_module.trt, 'Runtime', return_value=mock_runtime), \
             patch('builtins.open', mock_open(read_data=b'engine')):
            trt_model = model_module.TRTModel('dummy.engine')
            trt_model.destroy()

        self.assertEqual(order, ['context', 'engine', 'runtime', 'logger'])
        mock_context.destroy.assert_called_once()
        mock_engine.destroy.assert_called_once()
        mock_runtime.destroy.assert_called_once()
        mock_logger.destroy.assert_called_once()


if __name__ == '__main__':
