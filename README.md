# Robotics Engineering Path

Twenty open-source repositories, in the order you would learn them: flash a board, read a sensor, design a circuit, move a motor, then give a robot a map, a path, vision, and a way to learn a task.

The order and the one-line descriptions come from [@0xMovez](https://x.com/0xMovez): [the list](https://x.com/0xMovez/status/2130358061873467816) and [the 6-month course article](https://x.com/0xMovez/status/2129225587289890865). This repository is an index of those links. Each project has its own authors, license, and documentation.

Take them in order. For each one, follow that project's own quick start and make one small thing happen before you open the next.

| Stage | Repos | What you can do afterward |
| --- | --- | --- |
| Boards and firmware | 01–04 | Flash code, read motion, and write firmware in C++ or Python |
| Circuits and wireless | 05–06 | Design a board and reach a robot over Wi-Fi or Bluetooth |
| Motion | 07–08 | Run a smooth brushless motor and precise stepper moves |
| Machines | 09–10 | Autopilot a drone, rover, or boat, or build a printable arm |
| Robot software | 11–13 | Wire sensors and motors together, map a room, and drive around obstacles |
| Vision | 14–15 | See objects, faces, and colors, including real-time detection |
| Algorithms and simulation | 16–18 | Read the core algorithms, test them in physics sim, and replay a run |
| Complete systems | 19–20 | Study a full humanoid and train a robot from demonstrations |

## Boards and firmware

### 01. [Arduino IDE](https://github.com/arduino/arduino-ide)

Write code and flash it to your board in one click.

### 02. [PlatformIO](https://github.com/platformio/platformio-core)

One toolchain for almost any board, right in VS Code. This repository is PlatformIO Core, the toolchain behind the VS Code extension and the CLI.

### 03. [i2cdevlib](https://github.com/jrowberg/i2cdevlib)

Robot feels tilt and movement through sensors.

### 04. [MicroPython](https://github.com/micropython/micropython)

Program any board with Python instead of C++.

## Circuits and wireless

### 05. [KiCad](https://github.com/KiCad/kicad-source-mirror)

Design your own PCB and order it for a few dollars.

The repository above is the GitHub mirror of KiCad. Development happens on GitLab, and pull requests on this mirror are not accepted.

### 06. [arduino-esp32](https://github.com/espressif/arduino-esp32)

Wi-Fi and Bluetooth, control your robot wirelessly.

## Motion

### 07. [SimpleFOC](https://github.com/simplefoc/Arduino-FOC)

Smooth, precise BLDC motor control from Arduino.

### 08. [Klipper](https://github.com/Klipper3d/klipper)

Precise stepper motion like in pro 3D printers.

## Machines

### 09. [ArduPilot](https://github.com/ArduPilot/ardupilot)

The autopilot behind open-source drones, rovers, and boats.

### 10. [SO-ARM100](https://github.com/TheRobotStudio/SO-ARM100)

3D print a robot arm and teach it to work on its own.

## Robot software

### 11. [ROS 2](https://github.com/ros2/ros2)

Connects sensors, motors, and logic into one brain.

### 12. [SLAM Toolbox](https://github.com/SteveMacenski/slam_toolbox)

Robot builds a map of the room and knows where it is.

### 13. [Nav2](https://github.com/ros-navigation/navigation2)

Robot plans a path and drives there on its own, around obstacles.

## Vision

### 14. [OpenCV](https://github.com/opencv/opencv)

Robot sees objects, faces, and colors through a camera.

### 15. [Ultralytics YOLO](https://github.com/ultralytics/ultralytics)

Real-time object detection right on the robot.

## Algorithms and simulation

### 16. [PythonRobotics](https://github.com/AtsushiSakai/PythonRobotics)

Every core robotics algorithm in plain Python.

### 17. [MuJoCo](https://github.com/google-deepmind/mujoco)

Test and train your robot in physics sim before you build it.

### 18. [Rerun](https://github.com/rerun-io/rerun)

Record and replay everything your robot saw and did.

## Complete systems

### 19. [Berkeley Humanoid Lite](https://github.com/HybridRobotics/berkeley-humanoid-lite)

A full humanoid robot for $4,312 in parts.

### 20. [LeRobot](https://github.com/huggingface/lerobot)

Show the robot a task a few dozen times, then it does it alone.

## All 20 links

1. https://github.com/arduino/arduino-ide
2. https://github.com/platformio/platformio-core
3. https://github.com/jrowberg/i2cdevlib
4. https://github.com/micropython/micropython
5. https://github.com/KiCad/kicad-source-mirror
6. https://github.com/espressif/arduino-esp32
7. https://github.com/simplefoc/Arduino-FOC
8. https://github.com/Klipper3d/klipper
9. https://github.com/ArduPilot/ardupilot
10. https://github.com/TheRobotStudio/SO-ARM100
11. https://github.com/ros2/ros2
12. https://github.com/SteveMacenski/slam_toolbox
13. https://github.com/ros-navigation/navigation2
14. https://github.com/opencv/opencv
15. https://github.com/ultralytics/ultralytics
16. https://github.com/AtsushiSakai/PythonRobotics
17. https://github.com/google-deepmind/mujoco
18. https://github.com/rerun-io/rerun
19. https://github.com/HybridRobotics/berkeley-humanoid-lite
20. https://github.com/huggingface/lerobot
