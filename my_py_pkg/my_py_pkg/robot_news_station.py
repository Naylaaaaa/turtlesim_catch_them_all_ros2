#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import String 
 
class RobotNewsStationNode(Node): 
    def __init__(self):
        super().__init__("robot_news_station") 
        self.declare_parameter("name","ROBOKO")
        self.name_= self.get_parameter("name").value
        self.publisher_= self.create_publisher(String, "robot_news",10) #cretae publisher, topic name is robot_news 
        self.timer_ =self.create_timer(0.5,self.publish_news)
        self.get_logger().info("robot news station is ready ")

    def publish_news(self):
        #create a msg then [ublidh it 
        msg = String()
        msg.data="hello, this is " + self.name_+ " from the robot news station"
        self.publisher_.publish(msg) #here publish it  

 
def main(args=None):
    rclpy.init(args=args)
    node = RobotNewsStationNode() # MODIFY NAME
    rclpy.spin(node)
    rclpy.shutdown()
 
 
if __name__ == "__main__":
    main()