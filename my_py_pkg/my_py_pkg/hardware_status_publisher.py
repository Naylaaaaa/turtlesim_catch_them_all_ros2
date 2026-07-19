#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.msg import HardwareStatus
 
class HardwareStatusPublisherNode(Node): # MODIFY NAME
    def __init__(self):
        super().__init__("hardware_status_publisher") # MODIFY NAME
        self.hw_status_pub_=self.create_publisher(HardwareStatus,"hardware_status",30)
        self.timer_=self.create_timer(1.0,self.publish_hw_status)
        self.get_logger().info("hw status publisher has been started") ##print 
    def publish_hw_status(self): ##function to crete a message and publish to a topic 
        msg=HardwareStatus()
        msg._temperature=43.7
        msg.are_motors_ready=True  ##create the msg 
        msg._debug_message="nothing special"
        self.hw_status_pub_.publish(msg) ##publish it 
       
def main(args=None):
    rclpy.init(args=args)
    node = HardwareStatusPublisherNode() # MODIFY NAME
    rclpy.spin(node)
    rclpy.shutdown()
 
 
if __name__ == "__main__":
    main()
    