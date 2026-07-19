# ROS2 TurtleSim Catch Them All

A ROS2 project where a hunter turtle chases and catches other turtles in the TurtleSim simulation.

## What This Project Does

- A hunter turtle autonomously chases other turtles
- When a turtle is caught, a new one spawns
- The chase continues forever in a loop
- Uses PD control for smooth chasing

## Packages Included

| Package | What it does |
|---------|--------------|
| `turtlesim_catch_them_all` | Main turtle catching nodes |
| `my_py_pkg` | Collection of ROS2 example nodes |
| `my_robot_interfaces` | Custom messages and services |
| `catch_turtles_bringup` | Launch files |
| `my_robot_bringup` | Additional launch files |

## What I Learned

- ROS2 nodes, topics, publishers, subscribers
- Custom messages and services
- Launch files
- PD control for trajectory tracking
- Service clients and servers

## How to Run

1. Source your ROS2 workspace:
```bash
source /opt/ros/humble/setup.bash
