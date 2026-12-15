# ROS 2 Mobile Robot Simulation & Autonomous Obstacle Avoidance

A ROS 2-based mobile robot project featuring custom URDF modelling, Gazebo simulation, LiDAR sensor integration, and Python-based autonomous obstacle avoidance.

## Project Overview

This project implements a differential-drive mobile robot in Gazebo with a simulated LiDAR sensor. A ROS 2 Python node processes LiDAR data to detect obstacles and automatically control the robot's movement.

## Features

- Custom mobile robot designed using URDF.
- Differential-drive configuration.
- Gazebo simulation environment.
- Simulated 360-degree LiDAR sensor.
- ROS 2 communication using publishers and subscribers.
- Autonomous obstacle detection and avoidance.
- Dynamic left/right turning based on available clearance.

## Project Structure

```text
robot_ws/
├── src/
│   ├── my_robot/
│   │   ├── launch/
│   │   │   └── gazebo.launch.py
│   │   ├── urdf/
│   │   │   └── my_robot.urdf
│   │   ├── worlds/
│   │   │   └── empty.world
│   │   ├── CMakeLists.txt
│   │   └── package.xml
│   │
│   └── obstacle_avoidance/
│       ├── obstacle_avoidance/
│       │   ├── __init__.py
│       │   └── obstacle_avoidance.py
│       ├── resource/
│       ├── test/
│       ├── setup.py
│       ├── setup.cfg
│       └── package.xml
│
├── .gitignore
└── README.md
```

## Technologies Used

- ROS 2
- Python
- URDF
- Gazebo Sim
- LiDAR
- Linux
- Git and GitHub

## Robot Model

The robot consists of:

- One base link.
- Two drive wheels.
- One LiDAR sensor mounted on the robot.
- Differential-drive control through Gazebo.

## Obstacle Avoidance Algorithm

The obstacle avoidance node subscribes to LiDAR measurements and publishes velocity commands.

**Working principle:**

1. Read LiDAR measurements from `/scan`.
2. Calculate minimum distances in front, left, and right directions.
3. Detect an obstacle when the front distance is below 0.8 meters.
4. Compare left and right clearance.
5. Turn toward the direction with more available space.
6. Resume forward movement when the front distance exceeds 1.0 meter.

## ROS 2 Topics

| Topic      | Message Type                | Purpose                 |
| ---------- | --------------------------- | ----------------------- |
| `/scan`    | `sensor_msgs/msg/LaserScan` | LiDAR measurements      |
| `/cmd_vel` | `geometry_msgs/msg/Twist`   | Robot velocity commands |
| `/odom`    | `nav_msgs/msg/Odometry`     | Robot odometry          |

## Installation and Setup

Make sure ROS 2, Gazebo Sim, `ros_gz_sim`, `robot_state_publisher`, and `colcon` are installed and compatible with your ROS 2 distribution.

Clone the repository:

```bash
git clone https://github.com/sumitraj7766/ROS2-Robot-Projects.git
cd ROS2-Robot-Projects
```

Source ROS 2:

```bash
source /opt/ros/<ros_distro>/setup.bash
```

Build the workspace:

```bash
colcon build
```

Source the workspace:

```bash
source install/setup.bash
```

## Running the Project

### 1. Launch Gazebo Simulation

```bash
ros2 launch my_robot gazebo.launch.py
```

This launches the Gazebo world and spawns the custom mobile robot.

### 2. Start Obstacle Avoidance

Open a new terminal and source both ROS 2 and the workspace:

```bash
source /opt/ros/<ros_distro>/setup.bash
source ~/ROS2-Robot-Projects/install/setup.bash
```

Run the obstacle avoidance node:

```bash
ros2 run obstacle_avoidance avoidance
```

## Learning Outcomes

- Understanding ROS 2 workspace and package structure.
- Creating robot models using URDF.
- Integrating LiDAR sensors with Gazebo.
- Working with ROS 2 topics and message types.
- Implementing publishers and subscribers in Python.
- Developing basic autonomous robot navigation logic.

## Future Improvements

- Add more complex Gazebo environments with obstacles.
- Improve obstacle avoidance and turning logic.
- Implement wall following.
- Integrate SLAM and map generation.
- Explore Nav2 for autonomous navigation.

## Author

**Sumit Kumar**

GitHub: [@sumitraj7766](https://github.com/sumitraj7766)

Portfolio: [sumitraj7766.github.io/portfolio](https://sumitraj7766.github.io/portfolio)

---

If you find this project useful, consider giving the repository a star!

