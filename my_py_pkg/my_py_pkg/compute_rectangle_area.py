#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.srv import ComputerRectangleArea
 
class ComputeReactangleAreaNode(Node): 
    def __init__(self):
        super().__init__("compute_area_server") 
        self.server_ = self.create_service(ComputerRectangleArea, "compute_rectangle_area",self.callback_compute_area)
        self.get_logger().info("add two ints server has started")

## when i receive a request, the callback is called 
    def callback_compute_area(self, request: ComputerRectangleArea.Request, response: ComputerRectangleArea.Response):
        response.area =request.width*request.length
        self.get_logger().info(str(request.width)+"*"+str(request.length)+"="+str(response.area))
        return response 

def main(args=None):
    rclpy.init(args=args)
    node = ComputeReactangleAreaNode() # MODIFY NAME
    rclpy.spin(node)
    rclpy.shutdown()
 
 
if __name__ == "__main__":
    main()
    