#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64

 
class ActivityNode(Node): # MODIFY NAME
    def __init__(self):
        super().__init__("number_publisher") # MODIFY NAME
        #declare the parameter and then get the parameter value 
        self.declare_parameter("number", 2)
        self.declare_parameter("timer_period", 1.0)
        self.number_=self.get_parameter("number").value 
        self.timer_period=self.get_parameter("timer_period").value 
        self.publisher_= self.create_publisher(Int64, "number", 10)
        self.timer_ = self.create_timer(self.timer_period,self.publisher_news)
        self.get_logger().info("number_publisher is starting")
     
            


    def publisher_news(self):
        msg=Int64()
        msg.data=self.number_
        self.publisher_.publish(msg) 

def main(args=None):
    rclpy.init(args=args)
    node = ActivityNode() # MODIFY NAME
    rclpy.spin(node)
    rclpy.shutdown()
 
 
if __name__ == "__main__":
    main()
    