#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from turtlesim.srv import Spawn 
from turtlesim.srv import Kill
from my_robot_interfaces.msg import Turtle
from my_robot_interfaces.msg import TurtleArray 
from my_robot_interfaces.srv import CatchTurtle
from functools import partial 
import math 
import random
 
class TurtleSpawnerNode(Node): # MODIFY NAME
    def __init__(self):
        super().__init__("turtle_spawner") # MODIFY NAME
        self.turtle_counter=2
        self.spawn_client=self.create_client(Spawn,"/spawn")
        self.kill_client=self.create_client(Kill,"/kill")
        self.declare_parameter("spawn_frequency",1.0)
        self.spawn_frequency=self.get_parameter("spawn_frequency").value
        self.spawn_timer=self.create_timer(1.0/self.spawn_frequency,self.call_spawn)
        self.alive_turtles=[]
        self.alive_turtles_publisher=self.create_publisher(TurtleArray, "alive_turtles",10)
        self.catch_turtle_service=self.create_service(CatchTurtle,"catch_turtle", self.callback_catch_turtle)
    def callback_catch_turtle(self, request__:CatchTurtle.Request,response__: CatchTurtle.Response):
        #call kill service
        self.call_kill_service(request__.name)
        response__.success=True
        return response__

    def call_kill_service (self,turtle_name):
        while not self.kill_client.wait_for_service(1.0):
             self.get_logger().info("waiting for service to kill respond")

        request_=Kill.Request()
        request_.name=turtle_name
        future_=self.kill_client.call_async(request_)
        future_.add_done_callback(partial(self.callback_call_kill_service,turtle_name=turtle_name))
    def callback_call_kill_service(self, future_,turtle_name):
        for (i,turtle) in enumerate(self.alive_turtles):
            if turtle.name==turtle_name:
                del self.alive_turtles[i]
                self.publish_alive_turtles()
                break 



    def call_spawn(self):
        while not self.spawn_client.wait_for_service(1.0):
            self.get_logger().info("waiting for the server to be available ")
        self.request=Spawn.Request()
        self.request.x=random.uniform(1.0,9.0)
        self.request.y=random.uniform(1.0,9.0)
        self.request.theta=random.uniform(0, 2*math.pi)
        self.request.name=f"turtle{self.turtle_counter}"
        turtle_name=self.request.name
        self.turtle_counter+=1

        future=self.spawn_client.call_async(self.request)
        future.add_done_callback(partial(self.calback_call_spawn,request=self.request))

    def calback_call_spawn(self, future,request):
        response:Spawn.Response=future.result()
        self.get_logger().info("NEW TURTLE SPAWNED "+str(response.name))
        new_turtle=Turtle()
        new_turtle.name=self.request.name
        new_turtle.x=self.request.x
        new_turtle.y=self.request.y
        new_turtle.theta=self.request.theta
        self.alive_turtles.append(new_turtle)
        self.publish_alive_turtles() # eaxh time we spawn we publish that is a way to avoid using another timer and void syncrons
        
    def publish_alive_turtles(self):
        msg= TurtleArray()
        msg.alive_turtles_list=self.alive_turtles
       
        self.alive_turtles_publisher.publish(msg)
        self.get_logger().info("nothing")


        

def main(args=None):
    rclpy.init(args=args)
    node = TurtleSpawnerNode() 
    
    rclpy.spin(node)
    rclpy.shutdown()
 
 
if __name__ == "__main__":
    main()
    
    
    