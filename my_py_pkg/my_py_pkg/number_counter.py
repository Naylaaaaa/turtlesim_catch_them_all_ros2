#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64
from example_interfaces.srv import SetBool

class ReceiverNode(Node): 
    def __init__(self):
        super().__init__("number_counter") 
        self.subscriber_=self.create_subscription(Int64, "number",self.callback_news,10) ##listens whenever receive , callback function is called whenever we receive a message 
        self.get_logger().info("Number counter started receiving the number")

        self.last_messagedata=0

        self.publisher_= self.create_publisher(Int64, "number_count",10) #cretae publisher, topic name is robot_news 
        self.get_logger().info("trasmitted to number counter topic ")

        self.server_=self.create_service(SetBool,"reset_counter", self.callback_check_bool)

    def callback_check_bool(self, request:SetBool.Request, response=SetBool.Response ):
        if request.data:
            self.last_messagedata=0
            response.success=True 
            response.message="counter is reset"
        else:
            response.success=False
            response.message="reset not performed"   
        return response
        

    def callback_news(self, msg: Int64):
        ##self.get_logger().info(str(msg.data)) we dont really need this 
    
        self.last_messagedata+=msg.data
        new_msg=Int64()
        new_msg.data=self.last_messagedata
        self.publish_=self.publisher_.publish(new_msg)

        

        
def main(args=None):
    rclpy.init(args=args)
    node = ReceiverNode() # MODIFY NAME
    rclpy.spin(node)
    rclpy.shutdown()
 
if __name__ == "__main__":
    main()