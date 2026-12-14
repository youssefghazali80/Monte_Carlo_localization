import unittest

import numpy as np

from ex6 import sample_motion_model_odometry


class MotionModelChecks(unittest.TestCase):
    def test_straight_motion_without_noise(self):
        pose = sample_motion_model_odometry([0, 0, 0], [0, 2, 0], [0, 0, 0, 0])
        np.testing.assert_allclose(pose, [2, 0, 0], atol=1e-12)

    def test_turn_and_move_without_noise(self):
        pose = sample_motion_model_odometry(
            [0, 0, 0], [np.pi / 2, 2, 0], [0, 0, 0, 0]
        )
        np.testing.assert_allclose(pose, [0, 2, np.pi / 2], atol=1e-12)


if __name__ == "__main__":
    unittest.main()
