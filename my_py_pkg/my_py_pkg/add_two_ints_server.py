
#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts 
 
class AddTwoIntsSerNodever(Node): 
    def __init__(self):
        super().__init__("Add_two_ints_server") 
        self.server_ = self.create_service(AddTwoInts, "add_two_ints",self.callback_add_two_ints)
        self.get_logger().info("add two ints server has started")

## when i receive a request, the callback is called 
    def callback_add_two_ints(self, request: AddTwoInts.Request, response: AddTwoInts.Response):
        response.sum =request.a+request.b 
        self.get_logger().info(str(request.a)+"+"+str(request.b)+"="+str(response.sum))
        return response 

def main(args=None):
    rclpy.init(args=args)
    node = AddTwoIntsSerNodever() # MODIFY NAME
    rclpy.spin(node)
    rclpy.shutdown()
 
 
if __name__ == "__main__":
    main()
    