#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose 
from my_robot_interfaces.msg import Turtle
from my_robot_interfaces.msg import TurtleArray 
from my_robot_interfaces.srv import CatchTurtle
from functools import partial
import math 
 
class ControllerNode(Node): 
    def __init__(self):
        super().__init__("turtle_controller") 
        self.target_x=8.0
        self.target_y=8.0
        self.turtle_to_catch_:Turtle=None
        self.pose_subscriber=self.create_subscription(Pose,"/turtle1/pose",self.callback_pose,10)
        self.velocity_publisher=self.create_publisher(Twist,"/turtle1/cmd_vel",10)
        self.alive_turtles_subscriber=self.create_subscription(TurtleArray, "alive_turtles",self.callback_alive_turtles,10)
        self.pose_:Pose=None # save it as a class attribute 
        self.control_loop_timer=self.create_timer(0.01, self.control_loop)
        self.catch_turtle_client=self.create_client(CatchTurtle, "catch_turtle")
        
        self.declare_parameter("catch_closest_first",True)
        self.catch_closest_first=self.get_parameter("catch_closest_first").value



    def call_catch_turtle_service(self,turtle_name):
        while not self.catch_turtle_client.wait_for_service(1.0):
             self.get_logger().info("waiting for service to catch turtle respond")

        request_=CatchTurtle.Request()
        request_.name= turtle_name
        future_=self.catch_turtle_client.call_async(request_)
        future_.add_done_callback(partial(self.callback_call_catch_service,turtle_name=turtle_name))
    def callback_call_catch_service(self, future_,turtle_name):
        response=CatchTurtle.Response=future_.result()
        if not response.success:
            self.get_logger().error("turtle cannot be removed")

    def callback_alive_turtles(self,msg:TurtleArray):
        if len(msg.alive_turtles_list)>0:
            if self.catch_closest_first:

                closest_turtle=None
                closest_turtle_distance=None
                for turtle in msg.alive_turtles_list:
                    dist_x=turtle.x-self.pose_.x
                    dist_y=turtle.y-self.pose_.y
                    distance = math.sqrt(dist_x**2 + dist_y**2)
                    if closest_turtle==None or distance< closest_turtle_distance:
                        closest_turtle=turtle 
                        closest_turtle_distance=distance 
                self.turtle_to_catch_=closest_turtle

            else:
                self.turtle_to_catch_=msg.alive_turtles_list[0]


    def callback_pose(self,pose:Pose):
        self.get_logger().info("pose is successfully received")
        self.pose_=pose ##save the received pose inside te pose_ 

    def control_loop(self):
        if self.pose_ is None or self.turtle_to_catch_ is None :
            return

        cmd = Twist()

    
        dx = self.turtle_to_catch_.x - self.pose_.x
        dy = self.turtle_to_catch_.y - self.pose_.y
        distance = math.sqrt(dx**2 + dy**2)

       
        goal_theta = math.atan2(dy, dx)

       
        diff_theta = goal_theta - self.pose_.theta
        while diff_theta > math.pi:
            diff_theta -= 2 * math.pi
        while diff_theta < -math.pi:
            diff_theta += 2 * math.pi

        #rotate until im facing the goal
        if abs(diff_theta) > 0.03:  
            cmd.angular.z = 4.0 * diff_theta 
            cmd.linear.x = 0.0  

        #once facing the goal start loving
        elif distance > 0.1:
            cmd.linear.x = 5.0 * distance  
            cmd.angular.z = 0.0  #do not turn while moving 

        else:
            cmd.linear.x = 0.0
            cmd.angular.z = 0.0  
            self.get_logger().info("i wont move")
            self.call_catch_turtle_service(self.turtle_to_catch_.name)
            self.turtle_to_catch_=None
        self.velocity_publisher.publish(cmd)

        
 
def main(args=None):
    rclpy.init(args=args)
    node = ControllerNode() 
    rclpy.spin(node)
    rclpy.shutdown()
 
 
if __name__ == "__main__":
    main()
    