
import math
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist


class ObstacleAvoidance(Node):

    def __init__(self):
        super().__init__('obstacle_avoidance')

        self.publisher = self.create_publisher(
            Twist, '/cmd_vel', 10
        )

        self.subscription = self.create_subscription(
            LaserScan, '/scan', self.scan_callback, 10
        )

        # Remember the selected turning direction
        self.turn_direction = 0

        self.get_logger().info('Obstacle Avoidance Started!')

    def get_distance(self, msg, start_angle, end_angle):

        values = []

        for i, distance in enumerate(msg.ranges):

            angle = msg.angle_min + i * msg.angle_increment

            if start_angle <= angle <= end_angle:
                if (math.isfinite(distance)
                        and msg.range_min < distance < msg.range_max):
                    values.append(distance)

        return min(values) if values else msg.range_max

    def scan_callback(self, msg):

        # ROS angles: positive = left, negative = right
        front = self.get_distance(msg, -0.40, 0.40)
        left = self.get_distance(msg, 0.50, 1.50)
        right = self.get_distance(msg, -1.50, -0.50)

        command = Twist()

        # Select a direction only once
        if self.turn_direction == 0 and front < 0.8:

            if left > right:
                self.turn_direction = 1
                self.get_logger().info('Obstacle detected: Turning LEFT')
            else:
                self.turn_direction = -1
                self.get_logger().info('Obstacle detected: Turning RIGHT')

        # Continue turning until front is clear
        if self.turn_direction != 0:

            if front > 1.0:
                self.turn_direction = 0
                self.get_logger().info('Path clear: Moving forward')

            else:
                command.linear.x = 0.0
                command.angular.z = 0.5 * self.turn_direction

        # Move forward when there is no obstacle
        if self.turn_direction == 0:
            command.linear.x = 0.2
            command.angular.z = 0.0

        self.publisher.publish(command)


def main(args=None):

    rclpy.init(args=args)
    node = ObstacleAvoidance()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.publisher.publish(Twist())
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

