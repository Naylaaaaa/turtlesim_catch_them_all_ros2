#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts
 
 

 
 
def main(args=None):
    rclpy.init(args=args)
    node = Node("add_two_ints_client_no_oop") # MODIFY NAME
##create a client then send a request 
    client=node.create_client(AddTwoInts,"add_two_ints" )
    while not client.wait_for_service(1.0):
        node.get_logger().warn("waiting for add two ints server")


    ###create a request
    request=AddTwoInts.Request()
    request.a=3
    request.b=8
    ##send the request 
    future= client.call_async(request)
    ##make the node spin until the request is received 
    rclpy.spin_until_future_complete(node, future) 
    ##get the resoonse 
    response=future.result()
    ##print the response or do whateve with it 
    node.get_logger().info(str(request.a)+"+"+str(request.b)+"="+str(response))
    ###turn off the node 
    rclpy.shutdown()
if __name__ == "__main__":
    main()
     