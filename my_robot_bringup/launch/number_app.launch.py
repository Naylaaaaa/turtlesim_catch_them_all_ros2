from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os 
def generate_launch_description():
    ld=LaunchDescription()
    param_config=os.path.join(get_package_share_directory("my_robot_bringup"),
                              "config","number_app.yaml")
    number_publisher = Node( ##create launch file node object not same with the other object node(
        package ="my_py_pkg",
        executable ="number_publisher",
        name="my_number_publisher",
        remappings=[("number","/my_number")],
            # parameters=[
    #     {"number":12},
    #     {"timer_period":1.3}

    # ]
        
        parameters=[param_config]
    )
    number_counter = Node( ##create launch file node object not same with the other object node(
    package ="my_py_pkg",
    executable ="number_counter",
    name="my_number_counter",
    remappings=[("/number","/my_number")]

    
    )
    ##to say we want to start them 
    ld.add_action(number_publisher)
    ld.add_action(number_counter)
    


    
    



    return ld 