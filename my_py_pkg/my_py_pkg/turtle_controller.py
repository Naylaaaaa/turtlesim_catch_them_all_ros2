#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from turtlesim.srv import Kill
from my_robot_interfaces.msg import TurtleArray
from my_robot_interfaces.srv import CatchTurtle
#from geometry_msgs.msg import Pose
import math

class MyCustomNode(Node):
    def __init__(self):
        super().__init__("turtle_controller")
        self.controller_subscriber_ = self.create_subscription(
            TurtleArray, "alive_turtles", self.callback_alive_turtles, 10
        )
        # self.pose_subscriber_ = self.create_subscription(
        #     Pose, "turtle1/pose", self.callback_pose, 10
        # )
        self.kill_client_ = self.create_client(CatchTurtle, "catch_turtle")
        self.min_distance = 1000
        self.closest_x = 20
        self.closest_y = 20
        self.closest_turtle = None
        self.previous_killed = None
        self.xp = 5.54  # default
        self.yp = 5.54  # default

    def callback_pose(self, pose):
        self.xp = pose.x
        self.yp = pose.y

    def call_turtle_to_kill(self):
        while not self.kill_client_.wait_for_service(1.0):
            self.get_logger().warn("Waiting for catch_turtle server")
        request = CatchTurtle.Request()
        request.caught_turtle = self.closest_turtle
        future = self.kill_client_.call_async(request)
        future.add_done_callback(self.callback_turtle_to_kill)

    def callback_turtle_to_kill(self, future):
        response = future.result()
        self.get_logger().info("got response " + str(response.success))

    def callback_alive_turtles(self, data):
        self.min_distance = float('inf')
        for turtle in data.alive_turtles_list:
            name = turtle.name
            x = turtle.x
            y = turtle.y
            distance = math.sqrt((self.xp - x) ** 2 + (self.yp - y) ** 2)
            if distance < self.min_distance:
                self.min_distance = distance
                self.closest_x = x
                self.closest_y = y
                self.closest_turtle = name

        if self.closest_turtle and self.closest_turtle != self.previous_killed:
            self.call_turtle_to_kill()
            self.previous_killed = self.closest_turtle

def main(args=None):
    rclpy.init(args=args)
    node = MyCustomNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()
