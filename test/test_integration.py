import time
import unittest

import launch
import launch_ros
import launch_testing.actions
import rclpy
from turtlesim_msgs.msg import Pose


def generate_test_description():
    return (
        launch.LaunchDescription(
            [
                launch_ros.actions.Node(
                    package='turtlesim',
                    executable='turtlesim_node',
                    name='turtle1',
                ),
                launch.actions.TimerAction(
                    period=0.5,
                    actions=[launch_testing.actions.ReadyToTest()],
                ),
            ]
        ),
        {},
    )


class TestTurtleSim(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        rclpy.init()

    @classmethod
    def tearDownClass(cls):
        rclpy.shutdown()

    def setUp(self):
        self.node = rclpy.create_node('test_node')

    def tearDown(self):
        self.node.destroy_node()

    def test_pose(self):
        msgs = []
        sub = self.node.create_subscription(
            Pose,
            'turtle1/pose',
            lambda msg: msgs.append(msg),
            10,
        )

        end = time.time() + 5
        while time.time() < end:
            rclpy.spin_once(self.node, timeout_sec=1)

        assert len(msgs) > 10


@launch_testing.post_shutdown_test()
class TestShutdown(unittest.TestCase):

    def test_exit(self, proc_info):
        launch_testing.asserts.assertExitCodes(proc_info)
        # update test
