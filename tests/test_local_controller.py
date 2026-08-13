import unittest
from unittest.mock import patch, MagicMock

from jetbot.local_controller import LocalController


class TestLocalController(unittest.TestCase):
    @patch('jetbot.local_controller.pygame')
    def test_init_joystick_values_uses_button_loop_index(self, mock_pygame):
        mock_joystick = MagicMock()
        mock_joystick.get_name.return_value = "Test Controller"
        mock_joystick.get_id.return_value = 0
        mock_joystick.get_numbuttons.return_value = 2
        mock_joystick.get_numaxes.return_value = 3
        mock_joystick.get_axis.side_effect = [0.5, -0.5, 0.0]
        mock_joystick.get_button.side_effect = [True, False]

        mock_pygame.joystick.get_count.return_value = 1
        mock_pygame.joystick.Joystick.return_value = mock_joystick
        mock_pygame.event.get.return_value = []

        controller = LocalController(0)
        controller._running = False
        if controller._thread is not None:
            controller._thread.join(timeout=1.0)

        self.assertEqual(controller.axes[0].value, 0.5)
        self.assertEqual(controller.axes[1].value, -0.5)
        self.assertEqual(controller.axes[2].value, 0.0)

        self.assertEqual(controller.buttons[0].value, 1.0)
        self.assertTrue(controller.buttons[0].pressed)
        self.assertEqual(controller.buttons[1].value, 0.0)
        self.assertFalse(controller.buttons[1].pressed)


if __name__ == '__main__':
    unittest.main()
