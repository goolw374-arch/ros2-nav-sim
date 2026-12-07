#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 Nav2 的 /cmd_vel 转发给 Gazebo 桥接订阅的 /controller/cmd_vel。

为什么需要它：这套仿真里 Gazebo 与 ROS 2 之间走 ros_gz_bridge，
桥接订阅的话题是 /controller/cmd_vel；而 Nav2 默认发布 /cmd_vel。
不加转发，导航会显示"正在规划"但车不动（手册第 6 节的坑）。

用法：
    ros2 run <this_pkg> cmd_vel_relay          # 默认 /cmd_vel -> /controller/cmd_vel
    python3 scripts/cmd_vel_relay.py --in /cmd_vel --out /controller/cmd_vel

也可以用带 remap 的 launch 传参，这里做成独立节点方便单独起。
"""
import argparse

import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class CmdVelRelay(Node):
    def __init__(self, src: str, dst: str, use_sim_time: bool) -> None:
        super().__init__("cmd_vel_relay")
        self.pub = self.create_publisher(Twist, dst, 10)
        self.sub = self.create_subscription(Twist, src, self._on_msg, 10)
        self.forwarded = 0
        self.get_logger().info(f"转发 {src} -> {dst}")

    def _on_msg(self, msg: Twist) -> None:
        self.pub.publish(msg)
        self.forwarded += 1
        if self.forwarded % 100 == 0:
            self.get_logger().info(f"已转发 {self.forwarded} 条")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="src", default="/cmd_vel", help="Nav2 发布的话题")
    ap.add_argument("--out", dest="dst", default="/controller/cmd_vel", help="桥接订阅的话题")
    ap.add_argument("--use-sim-time", action="store_true", help="与仿真时间同步（Gazebo 里建议开）")
    args, _ = ap.parse_known_args()

    rclpy.init()
    node = CmdVelRelay(args.src, args.dst, args.use_sim_time)
    if args.use_sim_time:
        node.set_parameters([rclpy.parameter.Parameter("use_sim_time", value=True)])
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
