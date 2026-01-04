import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Bool
import pandas as pd


class HealthPublisher(Node):
    def __init__(self):
        super().__init__('health_publisher')

        # Publishers
        self.health_pub = self.create_publisher(
            Float32,
            '/engine/health_index',
            10
        )
        self.alert_pub = self.create_publisher(
            Bool,
            '/engine/alert',
            10
        )

        # Load ML output CSV (absolute path = safest)
        self.data = pd.read_csv(
            '/home/jithin/anomaly_ml/results/engine_health_output.csv'
        )

        # Safety checks
        required_cols = [
            'engine_id',
            'cycle',
            'health_index_smoothed',
            'alert'
        ]
        for col in required_cols:
            if col not in self.data.columns:
                raise ValueError(f"Missing column in CSV: {col}")

        self.index = 0

        # Publish at 1 Hz (1 cycle per second)
        self.timer = self.create_timer(1.0, self.publish_data)

        self.get_logger().info('Health Publisher started')

    def publish_data(self):
        if self.index >= len(self.data):
            self.get_logger().info('End of data stream')
            return

        health_msg = Float32()
        alert_msg = Bool()

        # ✅ USE SMOOTHED HEALTH INDEX (Option 1)
        health_msg.data = float(
            self.data.loc[self.index, 'health_index_smoothed']
        )
        alert_msg.data = bool(
            self.data.loc[self.index, 'alert']
        )

        self.health_pub.publish(health_msg)
        self.alert_pub.publish(alert_msg)

        self.get_logger().info(
            f"Cycle {int(self.data.loc[self.index, 'cycle'])} | "
            f"Health={health_msg.data:.3f} | "
            f"Alert={alert_msg.data}"
        )

        self.index += 1


def main():
    rclpy.init()
    node = HealthPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

