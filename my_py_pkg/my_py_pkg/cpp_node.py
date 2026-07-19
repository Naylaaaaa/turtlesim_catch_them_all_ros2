#!/usr/bin/env python3 
import rclpy
from rclpy.node import Node 

class MyNode(Node): ##class inhirit from Node class
    def __init__(self): ##constructor 
        super().__init__("this_is_a_really_long_name_for_a_cpp_node")  
        self.counter_=0 
        self.get_logger().info("Hello world ritadj")
        self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        self.get_logger().info("Hello"+str(self.counter_))
        self.counter_+=1

def main(args=None):
    rclpy.init(args=args)
    node = MyNode()
    rclpy.spin(node) ##to keep the node alive to process things 

    rclpy.shutdown()

if __name__== "__main__":
    main() 