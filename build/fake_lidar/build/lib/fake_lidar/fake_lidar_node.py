#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import math

class FakeLidar(Node):

    def __init__(self):
        super().__init__('fake_lidar')
        self.publisher_ = self.create_publisher(LaserScan, '/scan', 10)
        self.timer = self.create_timer(0.1, self.publish_scan)

    def publish_scan(self):
        msg = LaserScan()

        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "laser_frame"

        msg.angle_min = 0.0
        msg.angle_max = 2 * math.pi
        msg.angle_increment = math.radians(1.0)

        msg.range_min = 0.1
        msg.range_max = 10.0

        num_readings = int((msg.angle_max - msg.angle_min) / msg.angle_increment)

        msg.ranges = [2.0] * num_readings  # 半徑 2m

        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = FakeLidar()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()