#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.srv import SetLed
 
class BatteryNode(Node): # MODIFY NAME
    def __init__(self):
        super().__init__("battery_client") # MODIFY NAME
        self.battery_client_=self.create_client(SetLed,"set_led")

        self.battery_state= True 

    def call_battery_state(self, led_state):
        while not self.battery_client_.wait_for_service(1.0):
            self.get_logger().warn("waiting for setled server")
        request=SetLed.Request()
        request.led_state = led_state
        future= self.battery_client_.call_async(request)
        future.add_done_callback(self.callback_battery_state)
        self.battery_state=True
        ##led_state=not self.battery_state
        ###after 4 sec battery state is falsse
        ##after 6 seconds battery state is false 
    def callback_battery_state(self, future):
            response=future.result()
            self.get_logger().info("got reponse"+ str(response.success))

 
def main(args=None):
    rclpy.init(args=args)
    node = BatteryNode() 
    node.call_battery_state(led_state)
    rclpy.spin(node)
    rclpy.shutdown()
 
 
if __name__ == "__main__":
    main()
    