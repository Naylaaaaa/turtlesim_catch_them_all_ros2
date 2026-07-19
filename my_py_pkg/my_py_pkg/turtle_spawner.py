#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from turtlesim.srv import Spawn 
from turtlesim.srv import Kill
from my_robot_interfaces.msg import Turtle
from my_robot_interfaces.msg import TurtleArray 
from my_robot_interfaces.srv import CatchTurtle
import random
 
class TurtleSpawnerNode(Node): # MODIFY NAME
    def __init__(self):
        super().__init__("turtle_spawner") # MODIFY NAME
        self.turtle_counter = 2 #to keep the initial turtle alive
        self.list_spawned_turtles=[]
        ##catch_turtle_server
        self.kill_server_=self.create_service(CatchTurtle,"catch_turtle",self.callback_kill_server)
        #create a client for serice spawn 
        self.client_=self.create_client(Spawn,"/spawn") 
        #publisher
        self.publisher_spawner_=self.create_publisher(TurtleArray,"alive_turtles",10)
        #client of the kill service 
        self.client_kill_=self.create_client(Kill,"/kill")
        #creating timers to call the methods 
        self.timer1_=self.create_timer(0.8,self.publisher_turtles_states)
        self.timer2_=self.create_timer(0.5,self.call_spawner)
        #self.timer3_=self.create_timer(1.5,self.call_killer)
        self.spawn_request=None
        self.spawn_response=None
        self.kill_request=None 
        self.list_alive_turtles={}

 ###########################3killing the closest one##########################
    def callback_kill_server(self, request: CatchTurtle.Request, response:CatchTurtle.Response):
        self.dead = request.caught_turtle
        if self.dead in self.list_alive_turtles and self.dead != "turtle1":
            self.call_killer()
            response.success = True
        else:
            self.get_logger().warn(f"Cannot kill: {self.dead} not in alive list or is turtle1")
            response.success = False
        return response
    
#############code for kill client#####################
    def call_killer(self):
         self.kill_request= Kill.Request()
         #self.kill_request.name=self.spawn_request.name
         self.kill_request.name= self.dead
         
         
         if self.kill_request.name != "turtle1" and self.kill_request.name in self.list_alive_turtles:
            del self.list_alive_turtles[self.kill_request.name]


         future= self.client_kill_.call_async(self.kill_request)
         future.add_done_callback(self.callback_killer)

    
    def callback_killer(self, future):
            self.kill_response=future.result()
            self.get_logger().info(f"Turtle {self.kill_request.name}  #killed successfully.")
############################################################


###################code for spawn client#######################
    def call_spawner(self):
        
        self.spawn_request=Spawn.Request()
        self.spawn_request.x=random.uniform(1.0,10.0)
        self.spawn_request.y=random.uniform(1.0,10.0)
        self.spawn_request.theta=random.uniform(0,180)
        self.spawn_request.name = f"turtle{self.turtle_counter}" 
        self.turtle_counter+=1
        self.list_spawned_turtles.append(self.spawn_request.name)
        self.list_alive_turtles[self.spawn_request.name] = (self.spawn_request.x, self.spawn_request.y)

    
        future= self.client_.call_async(self.spawn_request)
        future.add_done_callback(self.callback_spawner)

    def callback_spawner(self, future):
            self.spawn_response=future.result()
            
            if self.spawn_response and self.spawn_request:
                name = self.spawn_request.name
                x = self.spawn_request.x
                y = self.spawn_request.y
                theta=self.spawn_request.theta
                self.list_alive_turtles[name] = (x, y,theta)
                self.get_logger().info(f"Spawned turtle: {name}")
#################################################################                #####################


###############3code to publish turtles states########################
    def publisher_turtles_states(self):
        if self.spawn_request is None or self.spawn_response is None:
            return  
        msg=TurtleArray()
        # msg.name=self.spawn_response.name
        # msg.x=self.spawn_request.x
        # msg.y=self.spawn_request.y
        
        #msg.alive_turtles_list = self.list_alive_turtles
        msg.alive_turtles_list=[]
        for name, (x, y,theta) in self.list_alive_turtles.items():
            turtle_msg = Turtle()
            turtle_msg.name = name
            turtle_msg.x = x
            turtle_msg.y = y
            turtle_msg.theta=theta 
            msg.alive_turtles_list.append(turtle_msg)
        self.publisher_spawner_.publish(msg) 
       
    
 
def main(args=None):
    rclpy.init(args=args)
    node = TurtleSpawnerNode() # MODIFY NAME
    rclpy.spin(node)
    rclpy.shutdown()
 
 
if __name__ == "__main__":
    main()
    
    
    